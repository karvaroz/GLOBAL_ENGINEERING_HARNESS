"""Run resource manifest and end-of-run cleanup (AI-ORCH-008, AI-ORCH-009, AI-ORCH-010; D-80).

A run records every resource it creates in a manifest when it creates it. At the end of the run, whether
it succeeded or not, `reconcile` checks each entry and removes only temporary resources that pass every
AI-ORCH-009 check, using the non-forcing command for each. Anything it cannot check is kept and reported.
It never scans the machine: the manifest is the only source of what the run owns.

Usage:
  python3 -I kb/tools/run_cleanup.py init --notes DIR --repo REPO [--target BRANCH] [--deliverable BRANCH]
      [--scratch-dir DIR] [--run-id ID]
  python3 -I kb/tools/run_cleanup.py record --manifest FILE --type TYPE --id ID [--role temporary]
      [--how TEXT] [--repo REPO] [--target BRANCH] [--pushed-ref REF] [--pid PID] [--volumes run-only]
      [--rmi-local] [--ignored-ok GLOB ...]
  python3 -I kb/tools/run_cleanup.py reconcile --manifest FILE [--apply] [--report FILE]
      [--run-outcome TEXT] [--playbook ID] [--tasks IDS] [--approval ID] [--docker CMD]
  python3 -I kb/tools/run_cleanup.py --self-test

Without --apply, reconcile removes nothing and reports what it would remove.

Manifest (JSON Lines, outside the repository, no secret values). The first line is the run header:
  {"kind": "run", "run_id", "created_at", "repo", "target_branch", "deliverable_branch", "scratch_dir"}
Each later line is one resource:
  {"kind": "resource", "type", "id", "role", "how", "created_at", ...type fields}
  type        id                        fields                                         removal (with --apply)
  worktree    absolute path             repo, ignored_ok                               git worktree remove <path> (never prune)
  branch      local branch name         repo, target, pushed_ref                       git branch -d <name>
  compose     run ID, or run ID + -name volumes ("run-only"), rmi_local                docker compose -p <name> down --remove-orphans
  container   container name or ID      (label com.harness.run-id = run ID)            docker stop, docker rm
  network     network name              (label com.harness.run-id = run ID)            docker network rm
  volume      volume name               (label com.harness.run-id = run ID)            docker volume rm
  image       image ID or reference     (label com.harness.run-id = run ID)            docker image rm
  path        absolute path             (inside the header's scratch_dir)              delete the file or directory
  process     PID                       cmdline, starttime (read from /proc)           SIGTERM to the PID, never SIGKILL
  database, port, other                 note                                           none: kept, listed as a manual step
role: "temporary" (the default), "deliverable" or "persistent". Only temporary resources are removed.
"""
import argparse, datetime, fnmatch, json, os, re, shutil, signal, subprocess, sys, tempfile, time

TYPES = ('worktree', 'branch', 'compose', 'container', 'network', 'volume', 'image', 'path', 'process',
         'database', 'port', 'other')
ORDER = ('process', 'compose', 'container', 'network', 'volume', 'image', 'worktree', 'branch', 'path',
         'database', 'port', 'other')
ROLES = ('temporary', 'deliverable', 'persistent')
LABEL = 'com.harness.run-id'
LABELS = {'worktree': 'Git worktrees', 'branch': 'Git branches', 'compose': 'Docker Compose projects',
          'container': 'Docker containers', 'network': 'Docker networks', 'volume': 'Docker volumes',
          'image': 'Docker images', 'path': 'Temporary files', 'process': 'Background processes',
          'database': 'Temporary databases and fixtures', 'port': 'Ports and tunnels', 'other': 'Other'}


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _env():
    # Under a git hook, GIT_DIR and friends point at another repository (QA-STRAT-012).
    return {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}


def sh(cmd, cwd=None):
    """Run a command without a shell; return (exit code, stdout, stderr)."""
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=_env(), timeout=300)
    except (OSError, subprocess.TimeoutExpired) as e:
        return 127, '', str(e)
    return p.returncode, p.stdout, p.stderr


def _inside(path, root):
    path, root = os.path.realpath(path), os.path.realpath(root)
    return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


# ---------------------------------------------------------------- manifest

def read_manifest(path):
    with open(path, encoding='utf-8') as f:
        lines = [json.loads(l) for l in f if l.strip()]
    if not lines or lines[0].get('kind') != 'run' or not lines[0].get('run_id'):
        raise ValueError('the first manifest line must be the run header (kind "run" with run_id)')
    for n, e in enumerate(lines[1:], 2):
        if e.get('kind') != 'resource' or e.get('type') not in TYPES or not str(e.get('id', '')).strip():
            raise ValueError(f'line {n}: not a resource entry with a known type and an id')
        if e.get('role', 'temporary') not in ROLES:
            raise ValueError(f'line {n}: role must be one of {", ".join(ROLES)}')
    return lines[0], lines[1:]


def init(notes, repo, target=None, deliverable=None, scratch_dir=None, run_id=None):
    run_id = run_id or 'h-' + datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d-%H%M%S') + '-' + os.urandom(2).hex()
    if not re.fullmatch(r'[a-z0-9][a-z0-9_-]*', run_id):
        raise ValueError('run ID: lowercase letters, digits, dashes and underscores, starting with a letter or digit (a valid Compose project name)')
    repo = os.path.realpath(repo)
    if _inside(notes, repo):
        raise ValueError('the manifest lives outside the repository (AI-ORCH-008): choose a --notes folder outside it')
    if scratch_dir:
        sd, home = os.path.realpath(scratch_dir), os.path.realpath(os.path.expanduser('~'))
        if sd == os.sep or _inside(home, sd) or _inside(repo, sd) or _inside(sd, repo):
            raise ValueError('--scratch-dir must be a dedicated folder: not /, not your home folder or a folder above it, '
                             'and neither inside nor above the repository')
    os.makedirs(notes, exist_ok=True)
    path = os.path.join(os.path.realpath(notes), f'{run_id}.manifest.jsonl')
    if os.path.exists(path):
        raise ValueError(f'{path} already exists')
    head = {'kind': 'run', 'run_id': run_id, 'created_at': utc(), 'repo': repo, 'target_branch': target,
            'deliverable_branch': deliverable, 'scratch_dir': os.path.realpath(scratch_dir) if scratch_dir else None}
    with open(path, 'w', encoding='utf-8') as f:
        f.write(json.dumps(head) + '\n')
    return run_id, path


def record(manifest, rtype, rid, role='temporary', how='', **fields):
    _, entries = read_manifest(manifest)
    if rtype not in TYPES:
        raise ValueError(f'unknown type {rtype}')
    if role not in ROLES:
        raise ValueError(f'role must be one of {", ".join(ROLES)}')
    if rtype in ('worktree', 'path'):
        rid = os.path.realpath(rid)
    if any(e['type'] == rtype and str(e['id']) == str(rid) for e in entries):
        raise ValueError(f'{rtype} {rid} is already in the manifest')
    e = {'kind': 'resource', 'type': rtype, 'id': rid, 'role': role, 'how': how, 'created_at': utc()}
    if rtype == 'process':
        try:
            with open(f'/proc/{int(rid)}/cmdline', 'rb') as f:
                e['cmdline'] = f.read().decode('utf-8', 'replace')
            e['starttime'] = _starttime(int(rid))
        except (OSError, ValueError, IndexError):
            raise ValueError(f'process {rid} is not running or /proc is not available: cannot record it')
    e.update({k: v for k, v in fields.items() if v not in (None, [], False)})
    with open(manifest, 'a', encoding='utf-8') as f:
        f.write(json.dumps(e) + '\n')
    return e


# ---------------------------------------------------------------- checks per type
# Each returns (outcome, reason, command). outcome: removed, would-remove, kept, gone, failed.

def _first(text):
    """First non-empty line, whitespace collapsed: keeps tables intact and drops hints such as 'git branch -D'."""
    lines = [' '.join(l.split()) for l in (text or '').splitlines() if l.strip()]
    return (lines[0] if lines else 'no message')[:200].replace('|', '/')


def _do(apply, cmd, run, reason, cwd=None):
    if not apply:
        return 'would-remove', reason, ' '.join(cmd)
    rc, out, err = run(cmd, cwd)
    if rc == 0:
        return 'removed', reason, ' '.join(cmd)
    return 'failed', f'{" ".join(cmd)} refused: {_first(err or out)}', ' '.join(cmd)


def _worktrees(repo, run):
    rc, out, _ = run(['git', '-C', repo, 'worktree', 'list', '--porcelain'], None)
    if rc != 0:
        return None
    blocks, cur = [], None
    for line in out.splitlines():
        if line.startswith('worktree '):
            cur = {'path': os.path.realpath(line[9:])}
            blocks.append(cur)
        elif cur is not None and line:
            k, _, v = line.partition(' ')
            cur[k] = v or True
    return blocks


def do_worktree(e, head, apply, run):
    repo = e.get('repo') or head.get('repo')
    path = os.path.realpath(e['id'])
    wts = _worktrees(repo, run) if repo else None
    if wts is None:
        return 'kept', f'cannot list the worktrees of {repo!r}', ''
    match = [w for w in wts if w['path'] == path]
    if not match:
        if os.path.exists(path):
            return 'kept', 'path exists but is not a worktree of the repository; not removed', ''
        return 'gone', 'already removed', ''
    w = match[0]
    if w is wts[0]:
        return 'kept', 'main worktree: never removed', ''
    if 'locked' in w:
        return 'kept', 'worktree is locked', ''
    if head.get('deliverable_branch') and w.get('branch') == f'refs/heads/{head["deliverable_branch"]}':
        return 'kept', 'deliverable branch checked out here', ''
    if e.get('role', 'temporary') != 'temporary':
        return 'kept', f'role {e["role"]}', ''
    rc, out, err = run(['git', '-C', path, 'status', '--porcelain', '--ignored', '--untracked-files=all'], None)
    if rc != 0:
        return 'kept', f'git status failed: {_first(err)}', ''
    changed = [l for l in out.splitlines() if l and not l.startswith('!! ')]
    if changed:
        return 'kept', f'{len(changed)} uncommitted or untracked paths', ''
    ok = e.get('ignored_ok') or []
    ignored = [l[3:] for l in out.splitlines() if l.startswith('!! ')]
    unrecorded = [p for p in ignored if not any(fnmatch.fnmatch(p, g) or p.startswith(g.rstrip('*')) for g in ok)]
    if unrecorded:
        return 'kept', f'ignored files not recorded as created by the run (paths only, not read): {", ".join(unrecorded[:5])}', ''
    rc, sha, _ = run(['git', '-C', path, 'rev-parse', 'HEAD'], None)
    if rc != 0:
        return 'kept', 'cannot read the worktree HEAD', ''
    rc, refs, _ = run(['git', '-C', repo, 'for-each-ref', '--contains', sha.strip(), '--format=%(refname)',
                       'refs/heads', 'refs/remotes'], None)
    if rc != 0 or not refs.strip():
        return 'kept', 'its HEAD commit is on no branch or remote ref', ''
    return _do(apply, ['git', '-C', repo, 'worktree', 'remove', path], run,
               'clean, no unrecorded ignored files, HEAD on ' + refs.split()[0])


def do_branch(e, head, apply, run):
    repo = e.get('repo') or head.get('repo')
    name = str(e['id'])
    rc, _, _ = run(['git', '-C', repo, 'show-ref', '--verify', '--quiet', f'refs/heads/{name}'], None)
    if rc != 0:
        return 'gone', 'already deleted', ''
    if e.get('role', 'temporary') != 'temporary' or name == head.get('deliverable_branch'):
        return 'kept', 'deliverable branch' if name == head.get('deliverable_branch') else f'role {e["role"]}', ''
    wts = _worktrees(repo, run) or []
    used = [w['path'] for w in wts if w.get('branch') == f'refs/heads/{name}']
    if used:
        return 'kept', f'checked out in {used[0]}', ''
    target = e.get('target') or head.get('target_branch')
    if not target:
        return 'kept', 'no target branch recorded: cannot check it is merged', ''
    if run(['git', '-C', repo, 'rev-parse', '--verify', '--quiet', f'{target}^{{commit}}'], None)[0] != 0:
        return 'kept', f'target {target} not found', ''
    ref = f'refs/heads/{name}'  # never a tag of the same name
    if run(['git', '-C', repo, 'merge-base', '--is-ancestor', ref, target], None)[0] == 0:
        why = f'merged into {target}'
    elif e.get('pushed_ref') and run(['git', '-C', repo, 'merge-base', '--is-ancestor', ref, e['pushed_ref']], None)[0] == 0:
        why = f'contained in {e["pushed_ref"]}'
    else:
        return 'kept', f'has commits not in {target}' + (f' or {e["pushed_ref"]}' if e.get('pushed_ref') else ''), ''
    return _do(apply, ['git', '-C', repo, 'branch', '-d', name], run, why)


def _lines(out):
    return [l.strip() for l in out.splitlines() if l.strip()]


def do_compose(e, head, apply, run, docker):
    name = str(e['id'])
    rid = head['run_id']
    if name != rid and not name.startswith((rid + '-', rid + '_')):
        return 'kept', f'project name is not the run ID or prefixed by it ({rid}): not a stack this run started', ''
    flt = f'label=com.docker.compose.project={name}'
    rc, cont, err = run(docker + ['ps', '-aq', '--filter', flt], None)
    if rc != 0:
        return 'kept', f'docker unavailable: {_first(err)}', ''
    nets = _lines(run(docker + ['network', 'ls', '-q', '--filter', flt], None)[1])
    vols = _lines(run(docker + ['volume', 'ls', '-q', '--filter', flt], None)[1])
    own = set(_lines(cont))
    if not own and not nets and not vols:
        return 'gone', 'no containers, networks or volumes with its project label', ''
    if e.get('role', 'temporary') != 'temporary':
        return 'kept', f'role {e["role"]}', ''
    for n in nets:
        rc, out, _ = run(docker + ['network', 'inspect', n, '--format', '{{range $k, $v := .Containers}}{{$k}} {{end}}'], None)
        other = [c for c in out.split() if not any(c.startswith(o) or o.startswith(c[:12]) for o in own)]
        if rc != 0 or other:
            return 'kept', f'network {n} is used by containers outside the project', ''
    cmd = docker + ['compose', '-p', name, 'down', '--remove-orphans']
    if e.get('volumes') == 'run-only':
        for v in vols:
            users = _lines(run(docker + ['ps', '-aq', '--filter', f'volume={v}'], None)[1])
            if any(not any(u.startswith(o) or o.startswith(u) for o in own) for u in users):
                return 'kept', f'volume {v} is used by containers outside the project', ''
        cmd.append('--volumes')
    if e.get('rmi_local'):
        cmd += ['--rmi', 'local']
    keep = '' if e.get('volumes') == 'run-only' else f'; named volumes kept ({len(vols)})'
    return _do(apply, cmd, run, f'{len(own)} containers, {len(nets)} networks by project label{keep}')


def _owned(kind, rid, head, run, docker):
    rc, out, err = run(docker + [kind, 'inspect', rid, '--format', '{{index .%s "%s"}}' %
                                 ('Config.Labels' if kind in ('container', 'image') else 'Labels', LABEL)], None)
    if rc == 127:
        return 'unavailable', err
    if rc != 0:
        gone = re.search(r'No such (container|volume|image|object|network)|network \S+ not found', err or '', re.I)
        return (None if gone else False), err
    return out.strip() == head['run_id'], out.strip()


def do_docker(e, head, apply, run, docker):
    kind, rid = e['type'], str(e['id'])
    owned, val = _owned(kind, rid, head, run, docker)
    if owned == 'unavailable':
        return 'kept', f'docker unavailable: {_first(val)}', ''
    if owned is None:
        return 'gone', 'already removed', ''
    if owned is False:
        return 'kept', f'label {LABEL} is {val.strip()[:60]!r}, not this run: ownership not confirmed', ''
    if e.get('role', 'temporary') != 'temporary':
        return 'kept', f'role {e["role"]}', ''
    if kind == 'network':
        rc, out, _ = run(docker + ['network', 'inspect', rid, '--format', '{{len .Containers}}'], None)
        if rc != 0 or out.strip() != '0':
            return 'kept', 'containers are attached to it', ''
        return _do(apply, docker + ['network', 'rm', rid], run, 'run label, no containers attached')
    if kind == 'volume':
        if _lines(run(docker + ['ps', '-aq', '--filter', f'volume={rid}'], None)[1]):
            return 'kept', 'a container uses it', ''
        return _do(apply, docker + ['volume', 'rm', rid], run, 'run label, no container uses it')
    if kind == 'image':
        if _lines(run(docker + ['ps', '-aq', '--filter', f'ancestor={rid}'], None)[1]):
            return 'kept', 'a container uses it', ''
        return _do(apply, docker + ['image', 'rm', rid], run, 'run label, no container uses it')
    # container
    if not apply:
        return 'would-remove', 'run label', ' '.join(docker + ['stop', rid]) + '; ' + ' '.join(docker + ['rm', rid])
    rc, out, err = run(docker + ['stop', rid], None)
    if rc != 0:
        return 'failed', f'docker stop refused: {_first(err or out)}', ' '.join(docker + ['stop', rid])
    return _do(apply, docker + ['rm', rid], run, 'run label, stopped')


def do_path(e, head, apply, run):
    path = os.path.realpath(e['id'])
    if not os.path.lexists(path):
        return 'gone', 'already removed', ''
    if e.get('role', 'temporary') != 'temporary':
        return 'kept', f'role {e["role"]}', ''
    scratch = head.get('scratch_dir')
    if not scratch or not _inside(path, scratch) or os.path.realpath(scratch) == path:
        return 'kept', "outside the run's scratch directory: not removed", ''
    if head.get('repo') and _inside(path, head['repo']):
        return 'kept', 'inside the repository: not removed', ''
    if os.path.isdir(path) and any('.git' in d + f for _, d, f in os.walk(path)):
        return 'kept', 'contains a git checkout or worktree: record that as a worktree instead', ''
    if not apply:
        return 'would-remove', 'inside the scratch directory', f'delete {path}'
    try:
        shutil.rmtree(path) if os.path.isdir(path) and not os.path.islink(path) else os.remove(path)
    except OSError as x:
        return 'failed', f'delete failed: {x}', f'delete {path}'
    return 'removed', 'inside the scratch directory', f'delete {path}'


def _starttime(pid):
    # field 22 of /proc/<pid>/stat: start time in clock ticks since boot; with the PID it identifies one process
    with open(f'/proc/{pid}/stat', encoding='utf-8') as f:
        return f.read().rsplit(')', 1)[1].split()[19]


def _alive(pid):
    try:
        with open(f'/proc/{pid}/stat', encoding='utf-8') as f:
            return f.read().rsplit(')', 1)[1].split()[0] != 'Z'
    except OSError:
        return False


def do_process(e, head, apply, run):
    if not os.path.isdir('/proc'):
        return 'kept', 'no /proc: cannot confirm the process identity', ''
    try:
        pid = int(e['id'])
    except ValueError:
        return 'kept', 'PID is not a number', ''
    if not _alive(pid):
        return 'gone', 'not running', ''
    try:
        with open(f'/proc/{pid}/cmdline', 'rb') as f:
            cmdline = f.read().decode('utf-8', 'replace')
    except OSError:
        return 'gone', 'not running', ''
    try:
        start = _starttime(pid)
    except (OSError, IndexError):
        return 'gone', 'not running', ''
    if not e.get('cmdline') or cmdline != e['cmdline'] or start != e.get('starttime'):
        return 'kept', 'command line or start time differs from the record: the PID may have been reused', ''
    if e.get('role', 'temporary') != 'temporary':
        return 'kept', f'role {e["role"]}', ''
    if not apply:
        return 'would-remove', 'command line matches the record', f'kill -TERM {pid}'
    try:
        os.kill(pid, signal.SIGTERM)
    except OSError as x:
        return 'failed', f'SIGTERM failed: {x}', f'kill -TERM {pid}'
    for _ in range(50):
        if not _alive(pid):
            return 'removed', 'stopped with SIGTERM (the PID only; child processes not signalled)', f'kill -TERM {pid}'
        time.sleep(0.1)
    return 'failed', 'still running 5 s after SIGTERM; not forced', f'kill -TERM {pid}'


def reconcile(manifest, apply=False, docker=('docker',), run=sh):
    head, entries = read_manifest(manifest)
    docker = list(docker)
    results = []
    for t in ORDER:
        for e in [x for x in entries if x['type'] == t]:
            if t == 'worktree':
                r = do_worktree(e, head, apply, run)
            elif t == 'branch':
                r = do_branch(e, head, apply, run)
            elif t == 'compose':
                r = do_compose(e, head, apply, run, docker)
            elif t in ('container', 'network', 'volume', 'image'):
                r = do_docker(e, head, apply, run, docker)
            elif t == 'path':
                r = do_path(e, head, apply, run)
            elif t == 'process':
                r = do_process(e, head, apply, run)
            else:
                r = ('kept', 'no safe generic removal: manual step', '')
            results.append((e,) + r)
    # No `git worktree prune`: it is repository-wide and also drops the metadata of worktrees this run does not
    # own (for example ones Windows git created, whose paths WSL cannot reach). `git worktree remove` cleans up
    # its own metadata; here the run only confirms its removed worktrees are no longer listed.
    prune = []
    for repo in sorted({e.get('repo') or head.get('repo') for e in entries if e['type'] == 'worktree'} - {None}):
        listed = {w['path'] for w in (_worktrees(repo, run) or [])}
        still = [r[0]['id'] for r in results if r[0]['type'] == 'worktree' and r[1] == 'removed'
                 and (r[0].get('repo') or head.get('repo')) == repo and os.path.realpath(r[0]['id']) in listed]
        prune.append((repo, not still, ', '.join(still)))
    return head, results, prune


def report(head, results, prune, apply, meta=None):
    meta = meta or {}
    L = [f'# Cleanup report: run {head["run_id"]}', '',
         f'Template K099 T10 (AI-ORCH-010). Written by `kb/tools/run_cleanup.py` at {utc()}; '
         + ('cleanup applied.' if apply else '**dry run: nothing was removed.**'), '',
         '## 1. Header', '',
         f'- Run ID: {head["run_id"]} (manifest started {head.get("created_at")})',
         f'- Playbook: {meta.get("playbook") or "not given"}',
         f'- Task IDs: {meta.get("tasks") or "not given"}',
         f'- Approval ID: {meta.get("approval") or "not given"}',
         f'- Outcome of the run: {meta.get("outcome") or "not given"}',
         f'- Target branch: {head.get("target_branch") or "not recorded"}',
         f'- Deliverable branch: {head.get("deliverable_branch") or "not recorded"}', '',
         '## 2. Resources', '',
         '| Resource | Created | Removed | Already gone | Kept | Reason |', '|---|---|---|---|---|---|']
    done = ('removed', 'would-remove')
    for t in ORDER:
        rs = [r for r in results if r[0]['type'] == t]
        if not rs:
            L.append(f'| {LABELS[t]} | 0 | 0 | 0 | 0 | NOT_APPLICABLE: none in the manifest |')
            continue
        gone = sum(r[1] == 'gone' for r in rs)
        kept = [r for r in rs if r[1] not in done + ('gone',)]
        reason = '; '.join(sorted({r[2] for r in kept}))[:200] or ('already gone' if gone == len(rs) else 'all temporary entries passed the checks')
        L.append(f'| {LABELS[t]} | {len(rs)} | {sum(r[1] in done for r in rs)} | {gone} | {len(kept)} | {reason.replace("|", "/")} |')

    def items(sel, show_cmd=False):
        out = [f'- {r[0]["type"]} `{r[0]["id"]}`: {r[2]}' + (f' (`{r[3]}`)' if show_cmd and r[3] else '')
               for r in results if sel(r)]
        return out or ['- None']
    L += ['', '## 3. Removed' if apply else '## 3. Would be removed (dry run)', '']
    L += items(lambda r: r[1] in done, True)
    L += ['', 'Already gone (no command run):', '']
    L += items(lambda r: r[1] == 'gone')
    L += ['', '## 4. Kept on purpose', '']
    L += items(lambda r: r[1] == 'kept' and r[0].get('role', 'temporary') != 'temporary' or
               (r[1] == 'kept' and r[2] in ('deliverable branch', 'main worktree: never removed', 'deliverable branch checked out here')))
    L += ['', '## 5. Could not identify or remove', '']
    L += items(lambda r: r[1] == 'failed' or (r[1] == 'kept' and r[0].get('role', 'temporary') == 'temporary'
                                              and r[2] not in ('deliverable branch', 'main worktree: never removed', 'deliverable branch checked out here')))
    L += ['', '## 6. Manual steps left', '']
    manual = [f'- {r[0]["type"]} `{r[0]["id"]}`: {r[2]}. Decide whether to keep it; remove it only with the '
              'approval GOV-AUTH-005 and GOV-AUTH-007 require' for r in results
              if r[1] in ('kept', 'failed') and r[0].get('role', 'temporary') == 'temporary'
              and r[2] not in ('deliverable branch', 'main worktree: never removed', 'deliverable branch checked out here')]
    if not apply and any(r[1] == 'would-remove' for r in results):
        manual.insert(0, '- Run `run_cleanup.py reconcile --apply` to remove the resources listed in section 3')
    L += manual or ['- None']
    L += ['', '## 7. Limitations', '']
    lim = ['- Only resources in the manifest were considered; nothing else on the machine was scanned or touched.']
    for repo, ok, still in prune:
        lim.append(f'- `git worktree list` on {repo}: ' + ('no removed worktree is still listed' if ok else f'still listed: {still}')
                   + '. Repository-wide `git worktree prune` is not run: it would also drop worktrees this run does not own.')
    if not apply:
        lim.append('- Dry run: the outcomes are what `--apply` would do now; state can change before it runs.')
    L += lim
    return '\n'.join(L) + '\n'


# ---------------------------------------------------------------- self-test

def _git(cwd, *a):
    rc, out, err = sh(['git', '-C', cwd] + list(a))
    if rc != 0:
        raise RuntimeError(f'git {" ".join(a)}: {err}')
    return out.strip()


def self_test():
    try:
        return _self_test()
    except Exception as x:  # a broken self-test is a failure, never a crash of kb_check
        return [f'self-test raised {type(x).__name__}: {x}']


def _self_test():
    probs = []
    for k in [k for k in os.environ if k.startswith('GIT_')]:
        del os.environ[k]
    if not shutil.which('git'):
        return ['git not installed: self-test needs it']
    with tempfile.TemporaryDirectory() as t:
        repo, notes, scratch = os.path.join(t, 'repo'), os.path.join(t, 'notes'), os.path.join(t, 'scratch')
        os.makedirs(repo); os.makedirs(scratch)
        _git(repo, 'init', '-q', '-b', 'main')
        _git(repo, 'config', 'user.email', 'selftest@example.invalid'); _git(repo, 'config', 'user.name', 'selftest')
        _git(repo, 'config', 'commit.gpgsign', 'false')
        open(os.path.join(repo, '.gitignore'), 'w').write('*.log\ncache/\n')
        open(os.path.join(repo, 'a.txt'), 'w').write('a\n')
        _git(repo, 'add', '.'); _git(repo, 'commit', '-qm', 'base')
        for b in ('merged', 'unmerged', 'deliv', 'pre-existing'):
            _git(repo, 'branch', b)
        wt = {n: os.path.join(scratch, n) for n in ('clean', 'dirty', 'ign', 'ignok', 'unmerged')}
        _git(repo, 'worktree', 'add', '-q', wt['clean'], 'merged')
        _git(repo, 'worktree', 'add', '-q', '-b', 'w-dirty', wt['dirty'])
        _git(repo, 'worktree', 'add', '-q', '-b', 'w-ign', wt['ign'])
        _git(repo, 'worktree', 'add', '-q', '-b', 'w-ignok', wt['ignok'])
        _git(repo, 'worktree', 'add', '-q', wt['unmerged'], 'unmerged')
        wt['deliv'] = os.path.join(scratch, 'deliv')
        _git(repo, 'worktree', 'add', '-q', wt['deliv'], 'deliv')
        open(os.path.join(wt['unmerged'], 'u.txt'), 'w').write('u\n')
        _git(wt['unmerged'], 'add', '.'); _git(wt['unmerged'], 'commit', '-qm', 'unique work')
        _git(repo, 'tag', 'unmerged', 'main')  # a tag with the branch's name must not make it look merged
        open(os.path.join(wt['dirty'], 'new.txt'), 'w').write('x\n')
        open(os.path.join(wt['ign'], 'secret.log'), 'w').write('x\n')
        os.makedirs(os.path.join(wt['ignok'], 'cache')); open(os.path.join(wt['ignok'], 'cache', 'c'), 'w').write('x')
        tmpfile = os.path.join(scratch, 'tmp.txt'); open(tmpfile, 'w').write('x')
        outside = os.path.join(t, 'outside.txt'); open(outside, 'w').write('x')

        try:
            init(os.path.join(repo, 'notes'), repo, 'main')
            probs.append('init accepted a manifest folder inside the repository')
        except ValueError:
            pass
        for bad in (os.path.expanduser('~'), t, os.sep):
            try:
                init(os.path.join(t, 'notes-x'), repo, 'main', scratch_dir=bad, run_id='x-scratch')
                probs.append(f'init accepted the scratch directory {bad}')
            except ValueError:
                pass
        rid, man = init(notes, repo, 'main', 'deliv', scratch, run_id='selftest-run')
        for n in ('clean', 'dirty', 'ign', 'unmerged', 'deliv'):
            record(man, 'worktree', wt[n])
        record(man, 'worktree', wt['ignok'], ignored_ok=['cache/*'])
        record(man, 'worktree', repo)
        for b in ('merged', 'unmerged', 'deliv', 'w-ignok'):
            record(man, 'branch', b)
        record(man, 'path', tmpfile); record(man, 'path', outside)
        record(man, 'database', 'testdb', how='created by the test suite')
        try:
            record(man, 'branch', 'merged')
            probs.append('record accepted a duplicate entry')
        except ValueError:
            pass
        proc = subprocess.Popen(['sleep', '30'])
        try:
            if os.path.isdir('/proc'):
                for _ in range(50):  # wait until the child shows its own command line
                    try:
                        if open(f'/proc/{proc.pid}/cmdline', 'rb').read().startswith(b'sleep'):
                            break
                    except OSError:
                        pass
                    time.sleep(0.02)
                record(man, 'process', str(proc.pid))

            # Docker entries against a fake docker that answers from a table and logs every call.
            calls = []
            def fake(cmd, cwd=None):
                if cmd[0] != 'fakedocker':
                    return sh(cmd, cwd)
                calls.append(cmd)
                a = ' '.join(cmd[1:])
                table = {
                    'ps -aq --filter label=com.docker.compose.project=selftest-run': '111\n',
                    'network ls -q --filter label=com.docker.compose.project=selftest-run': 'n1\n',
                    'volume ls -q --filter label=com.docker.compose.project=selftest-run': 'v1\n',
                    'ps -aq --filter volume=v1': '111\n',
                    'ps -aq --filter label=com.docker.compose.project=selftest-run-b': '222\n',
                    'network ls -q --filter label=com.docker.compose.project=selftest-run-b': 'n2\n',
                    'volume ls -q --filter label=com.docker.compose.project=selftest-run-b': '',
                }
                if a in table:
                    return 0, table[a], ''
                if a.startswith('network inspect n1 --format {{range'):
                    return 0, '111abc ', ''
                if a.startswith('network inspect n2 --format {{range'):
                    return 0, '222abc 999other ', ''
                if a.startswith('container inspect c-own'):
                    return 0, 'selftest-run\n', ''
                if a.startswith('container inspect c-foreign'):
                    return 0, 'someone-else\n', ''
                if a.startswith('volume inspect vol-own'):
                    return 0, 'selftest-run\n', ''
                if a.startswith('volume inspect'):
                    return 1, '', 'Error: No such volume'
                if a.startswith(('compose -p', 'stop', 'rm', 'volume rm')):
                    return 0, '', ''
                return 0, '', ''
            record(man, 'compose', 'selftest-run', volumes='run-only')
            record(man, 'compose', 'selftest-run-b'); record(man, 'compose', 'supabase_x')
            record(man, 'container', 'c-own'); record(man, 'container', 'c-foreign')
            record(man, 'volume', 'vol-own'); record(man, 'volume', 'vol-gone')

            _, dry, _ = reconcile(man, apply=False, docker=['fakedocker'], run=fake)
            if any(r[1] in ('removed', 'failed') for r in dry) or not os.path.exists(tmpfile) or \
                    not os.path.isdir(wt['clean']) or any(c[1] in ('rm', 'stop') or 'down' in c for c in calls):
                probs.append('dry run changed something')
            if not _alive(proc.pid):
                probs.append('dry run stopped the process')

            calls.clear()
            head, res, prune = reconcile(man, apply=True, docker=['fakedocker'], run=fake)
            got = {(r[0]['type'], os.path.basename(str(r[0]['id'])) if r[0]['type'] in ('worktree', 'path') else str(r[0]['id'])): r[1] for r in res}
            want = {('worktree', 'clean'): 'removed', ('worktree', 'dirty'): 'kept', ('worktree', 'ign'): 'kept',
                    ('worktree', 'ignok'): 'removed', ('worktree', 'unmerged'): 'removed', ('worktree', 'repo'): 'kept', ('worktree', 'deliv'): 'kept',
                    ('branch', 'merged'): 'removed', ('branch', 'unmerged'): 'kept', ('branch', 'deliv'): 'kept',
                    ('branch', 'w-ignok'): 'removed',
                    ('path', 'tmp.txt'): 'removed', ('path', 'outside.txt'): 'kept', ('database', 'testdb'): 'kept',
                    ('compose', 'selftest-run'): 'removed', ('compose', 'selftest-run-b'): 'kept', ('compose', 'supabase_x'): 'kept',
                    ('container', 'c-own'): 'removed', ('container', 'c-foreign'): 'kept',
                    ('volume', 'vol-own'): 'removed', ('volume', 'vol-gone'): 'gone'}
            if os.path.isdir('/proc'):
                want[('process', str(proc.pid))] = 'removed'
            for k, v in want.items():
                if got.get(k) != v:
                    probs.append(f'{k[0]} {k[1]}: expected {v}, got {got.get(k)}')
            downs = [c for c in calls if 'down' in c]
            if downs != [['fakedocker', 'compose', '-p', 'selftest-run', 'down', '--remove-orphans', '--volumes']]:
                probs.append(f'compose down not scoped to the run project as expected: {downs}')
            flat = [' '.join(c) for c in calls]
            for bad in ('--force', ' -f', 'prune', '--rmi all', 'system', ' -D'):
                if any(bad in c for c in flat):
                    probs.append(f'a forcing or unscoped command was issued: {bad}')
            if not os.path.exists(outside):
                probs.append('a path outside the scratch directory was deleted')
            for n in ('dirty', 'ign'):
                if not os.path.isdir(wt[n]):
                    probs.append(f'worktree {n} was removed')
            if _git(repo, 'branch', '--list', 'unmerged') == '' or _git(repo, 'branch', '--list', 'pre-existing') == '':
                probs.append('an unmerged or unrecorded branch was deleted')
            if not prune or not prune[0][1]:
                probs.append('a removed worktree is still listed by git worktree list')
            gone_docker = do_docker({'type': 'container', 'id': 'c-own'}, head, True, sh, ['no-such-docker-binary-x'])
            if gone_docker[0] != 'kept' or 'docker unavailable' not in gone_docker[1]:
                probs.append(f'a missing docker binary was not reported as unavailable and kept: {gone_docker[:2]}')
            if os.path.isdir('/proc'):
                p2 = subprocess.Popen(['sleep', '30'])
                try:
                    time.sleep(0.2)
                    fake_e = {'type': 'process', 'id': str(p2.pid), 'starttime': '1',
                              'cmdline': open(f'/proc/{p2.pid}/cmdline', 'rb').read().decode()}
                    if do_process(fake_e, head, True, sh)[0] != 'kept' or not _alive(p2.pid):
                        probs.append('a process whose start time differs from the record was signalled')
                finally:
                    p2.terminate(); p2.wait()
            text = report(head, res, prune, True, {'outcome': 'self-test'})
            for need in ('| Git worktrees | 7 | 3 | 0 | 4 |', '## 5. Could not identify or remove', 'outside.txt',
                         'Docker networks | 0 | 0 | 0 | 0 | NOT_APPLICABLE', 'Already gone (no command run)'):
                if need not in text:
                    probs.append(f'report lacks {need!r}')
        finally:
            if proc.poll() is None:
                proc.terminate()
            proc.wait()
        # a malformed manifest is refused
        bad = os.path.join(t, 'bad.jsonl'); open(bad, 'w').write('{"kind": "resource", "type": "path", "id": "/x"}\n')
        try:
            read_manifest(bad)
            probs.append('a manifest without a run header was accepted')
        except ValueError:
            pass
    return probs


def main():
    if '--self-test' in sys.argv[1:]:
        probs = self_test()
        print('\n'.join(probs) or 'run_cleanup.py self-test: every planted case handled as expected')
        return 1 if probs else 0
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    a = sub.add_parser('init')
    a.add_argument('--notes', required=True); a.add_argument('--repo', required=True)
    a.add_argument('--target'); a.add_argument('--deliverable'); a.add_argument('--scratch-dir'); a.add_argument('--run-id')
    r = sub.add_parser('record')
    r.add_argument('--manifest', required=True); r.add_argument('--type', required=True, choices=TYPES)
    r.add_argument('--id', required=True); r.add_argument('--role', default='temporary', choices=ROLES)
    r.add_argument('--how', default=''); r.add_argument('--repo'); r.add_argument('--target'); r.add_argument('--pushed-ref')
    r.add_argument('--volumes', choices=['run-only']); r.add_argument('--rmi-local', action='store_true')
    r.add_argument('--ignored-ok', nargs='*', default=[])
    c = sub.add_parser('reconcile')
    c.add_argument('--manifest', required=True); c.add_argument('--apply', action='store_true'); c.add_argument('--report')
    c.add_argument('--run-outcome'); c.add_argument('--playbook'); c.add_argument('--tasks'); c.add_argument('--approval')
    c.add_argument('--docker', default='docker', help='docker command (default: docker)')
    o = ap.parse_args()
    try:
        if o.cmd == 'init':
            rid, path = init(o.notes, o.repo, o.target, o.deliverable, o.scratch_dir, o.run_id)
            print(json.dumps({'run_id': rid, 'manifest': path}))
        elif o.cmd == 'record':
            e = record(o.manifest, o.type, o.id, o.role, o.how, repo=o.repo, target=o.target, pushed_ref=o.pushed_ref,
                       volumes=o.volumes, rmi_local=o.rmi_local, ignored_ok=o.ignored_ok)
            print(json.dumps(e))
        else:
            head, res, prune = reconcile(o.manifest, o.apply, o.docker.split())
            text = report(head, res, prune, o.apply, {'outcome': o.run_outcome, 'playbook': o.playbook,
                                                     'tasks': o.tasks, 'approval': o.approval})
            if o.report:
                os.makedirs(os.path.dirname(os.path.abspath(o.report)), exist_ok=True)
                with open(o.report, 'w', encoding='utf-8') as f:
                    f.write(text)
            print(text)
    except (ValueError, OSError, json.JSONDecodeError) as x:
        print(f'run_cleanup.py: {x}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
