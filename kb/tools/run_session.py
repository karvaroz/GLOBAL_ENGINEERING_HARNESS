"""Run one harness session as a headless Claude Code CLI session and record it (D-48, D-49 A6).

Records what pilots 2 and 3 had to write by hand: the CLI's session_id, start and end times from the
clock (UTC), duration, cost, turns and permission denials. It also saves the session's final report,
taking it from the session transcript when the JSON result holds only a short last message (a session
that used background agents or scheduled wake-ups).

Usage:
  python3 -I kb/tools/run_session.py --worktree DIR --identity pilot4-session-1 --prompt-file PROMPT.md \\
      --notes DIR [--add-dir KB_DIR] [--allow TOOL ...] [--permission-mode default] [--settings JSON] [--model MODEL]
      [--scratch-dir DIR] [--offline-note TEXT] [--target-branch BRANCH] [--instructions FILE]
      [--max-budget-usd AMOUNT] [--dry-run]
  python3 -I kb/tools/run_session.py --self-test

Allowlist templates for K082 roles: kb/tools/allowlists/ (pass each line with --allow).

Writes to --notes (keep it outside the repository; results may be confidential):
  <identity>.session.json   session record
  <identity>.report.md      final report
  <identity>.raw.json       the CLI's JSON output
  <run-id>.manifest.jsonl   the run's resource manifest (AI-ORCH-008, D-80), named in the prompt
  <identity>.cleanup.md     dry-run cleanup report (K099 T10) written after the session ends for any reason, so a
                            session that stopped before its own cleanup still leaves one (AI-ORCH-009, AI-ORCH-010)
The session's prompt should name its identity; the runner adds a line asking the session to take times
from the clock (AI-LLMSEC-008 note, D-49).
"""
import argparse, contextlib, datetime, importlib.util, io, json, math, os, re, shutil, subprocess, sys, tempfile

CLOCK_LINE = ('Take every time you record from the clock (run `date -u +%FT%TZ`); never write an estimated time. '
              'The harness records this session\'s identity and start and end times itself.')


def cleanup_module():
    here = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location('run_cleanup', os.path.join(here, 'run_cleanup.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def cleanup_line(run_id, manifest):
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'run_cleanup.py')
    return (f'Run ID: {run_id}. Resource manifest: {manifest} (AI-ORCH-008). Record each worktree, branch, container, '
            f'Compose project (start it with -p {run_id}), temporary path or background process when you create it: '
            f'`python3 -I {tool} record --manifest {manifest} --type <type> --id <id>`. Before you finish, also after a '
            f'failure, run `python3 -I {tool} reconcile --manifest {manifest} --apply --report <path>` and put its T10 '
            'report in your final report (AI-ORCH-009, AI-ORCH-010).')


def budget(text):
    try:
        value = float(text)
    except ValueError:
        value = 0
    if not math.isfinite(value) or value <= 0:
        raise argparse.ArgumentTypeError(f'{text!r} is not a number above 0')
    return value


def utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def transcript_report(worktree, session_id, min_len=1500):
    """Last long assistant text in the session transcript, or ''."""
    slug = os.path.abspath(worktree).replace('/', '-').replace('_', '-').replace('.', '-')
    path = os.path.join(os.path.expanduser('~'), '.claude', 'projects', slug, f'{session_id}.jsonl')
    if not os.path.isfile(path):
        return ''
    best = ''
    with open(path, encoding='utf-8') as f:
        for line in f:
            try:
                m = json.loads(line)
            except json.JSONDecodeError:
                continue
            if m.get('type') != 'assistant':
                continue
            for c in m.get('message', {}).get('content', []):
                if c.get('type') == 'text' and len(c.get('text', '')) >= min_len:
                    best = c['text']
    return best


def result_fields(out):
    """Session record fields taken from the CLI's JSON result; result_subtype names why a run stopped."""
    denials = out.get('permission_denials') or []
    return {
        'session_id': out.get('session_id'),
        'is_error': out.get('is_error'),
        'result_subtype': out.get('subtype'),
        'num_turns': out.get('num_turns'),
        'duration_ms': out.get('duration_ms'),
        'total_cost_usd': out.get('total_cost_usd'),
        'permission_denials': len(denials),
        'denied_tools': sorted({d.get('tool_name', '?') for d in denials}),
    }


def permission_problems(dry_run):
    """The permission mode and the allowed tools must reach the command exactly as given, with nothing added."""
    base = ['--output-format', 'json', '--permission-mode']
    tools = ['Read', 'Bash(git log:*)']
    allow = [x for tool in tools for x in ('--allow', tool)]
    probs = []
    for options, want in (([], ['default']),
                          (['--permission-mode', 'acceptEdits'], ['acceptEdits']),
                          (allow, ['default', '--allowedTools'] + tools),
                          (['--permission-mode', 'plan'] + allow, ['plan', '--allowedTools'] + tools)):
        cmd = dry_run(None, *options)
        if cmd is None or cmd[:2] != ['claude', '-p'] or cmd[3:] != base + want:
            probs.append(f'permission options {options} do not reach the command unchanged')
    return probs


def record_problems(t, prompt_file):
    """Run main once against a stand-in CLI that returns a capped result, and read the saved session record."""
    stub_dir, worktree, notes = (os.path.join(t, d) for d in ('bin', 'worktree', 'notes'))
    os.makedirs(stub_dir)
    stub = os.path.join(stub_dir, 'claude')
    with open(stub, 'w', encoding='utf-8') as f:
        f.write('#!/bin/sh\necho \'{"is_error": true, "subtype": "error_max_budget_usd"}\'\n')
    os.chmod(stub, 0o755)
    saved = dict(os.environ)
    try:
        for name in [n for n in os.environ if n.startswith('GIT_')]:  # a hook's variables point elsewhere (QA-STRAT-012)
            del os.environ[name]
        os.environ['PATH'] = stub_dir + os.pathsep + os.environ.get('PATH', os.defpath)
        if shutil.which('claude') != stub:
            return ['the stand-in CLI cannot run here, so the session record is not checked']
        subprocess.run(['git', 'init', '-q', worktree], check=True, capture_output=True)
        with contextlib.redirect_stdout(io.StringIO()):
            main(['--worktree', worktree, '--identity', 'record', '--prompt-file', prompt_file, '--notes', notes])
        with open(os.path.join(notes, 'record.session.json'), encoding='utf-8') as f:
            rec = json.load(f)
    except (OSError, subprocess.CalledProcessError, SystemExit) as x:
        return [f'the session record cannot be checked: {type(x).__name__}: {x}']
    finally:
        os.environ.clear()
        os.environ.update(saved)
    if rec.get('result_subtype') != 'error_max_budget_usd':
        return ['the saved session record does not hold the result_subtype of a run stopped by its budget']
    return []


def self_test():
    """Problems found, or []. Uses --dry-run, and a stand-in for the CLI, so the real CLI never starts."""
    probs = []
    with tempfile.TemporaryDirectory() as t:
        prompt_file = os.path.join(t, 'prompt.md')
        with open(prompt_file, 'w', encoding='utf-8') as f:
            f.write('Do the task.')

        def dry_run(amount, *options):
            """The command for this budget (None: no budget option) and options, or None when they are refused."""
            out = io.StringIO()
            try:
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                    main(['--worktree', t, '--identity', 'self-test', '--prompt-file', prompt_file, '--notes', t,
                          '--dry-run'] + ([f'--max-budget-usd={amount}'] if amount else []) + list(options))
            except SystemExit:
                return None
            return json.loads(out.getvalue())['cmd']

        def prompt(cmd):
            return re.sub(r'\d{14}', '', cmd[cmd.index('-p') + 1])  # the run ID holds the time

        for bad in ('0', '-1', 'nan', 'inf', 'five'):
            if dry_run(bad) is not None:
                probs.append(f'budget {bad} accepted')
        cmd = dry_run('5')
        if cmd is None:
            probs.append('budget 5 refused')
        elif '--max-budget-usd' not in cmd or cmd[cmd.index('--max-budget-usd') + 1] != '5.0':
            probs.append('budget 5 does not reach the command')
        elif prompt(cmd) != prompt(dry_run(None)):
            probs.append('the budget changes the prompt')
        probs += permission_problems(dry_run)
        probs += record_problems(t, prompt_file)
    capped = result_fields({'is_error': True, 'subtype': 'error_max_budget_usd'})
    if capped.get('result_subtype') != 'error_max_budget_usd':
        probs.append('a run stopped by its budget does not record its result_subtype')
    if result_fields({}).get('result_subtype') is not None:
        probs.append('a run without a JSON result records a result_subtype')
    return probs


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv == ['--self-test']:
        probs = self_test()
        print('\n'.join(probs) if probs else 'self-test: every planted problem caught')
        return 1 if probs else 0
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--worktree', required=True)
    ap.add_argument('--identity', required=True, help='identity label the session records, e.g. pilot4-session-1')
    ap.add_argument('--prompt-file', required=True)
    ap.add_argument('--notes', required=True, help='output folder, outside the repository')
    ap.add_argument('--add-dir', action='append', default=[])
    ap.add_argument('--allow', action='append', default=[], help='an allowed tool, e.g. Read or "Bash(git log:*)"')
    ap.add_argument('--permission-mode', default='default',
                    help='default: only allowlisted tools run (D-61). acceptEdits also auto-accepts edits inside --add-dir folders, such as the KB')
    ap.add_argument('--scratch-dir', help='create this empty directory and pass it with --add-dir, for a throwaway worktree (D-61)')
    ap.add_argument('--offline-note', help='one line added to the prompt saying how tests are kept offline (D-61)')
    ap.add_argument('--model', help='model passed to the CLI, e.g. sonnet; recorded in the session record so trial runs can show the same model (D-86)')
    ap.add_argument('--settings', help='settings file or JSON for this session only, e.g. \'{"disableAllHooks": true}\' when a user-level hook rewrites commands (pilot 4)')
    ap.add_argument('--target-branch', help='branch the run\'s work merges into; temporary branches merged into it may be removed at cleanup (D-80)')
    ap.add_argument('--instructions', help='adapter file to give the session instead of the user\'s own instructions: starts '
                    'the CLI with --safe-mode (no CLAUDE.md, skills, plugins, hooks or MCP servers) and '
                    '--append-system-prompt-file FILE, so a trial run loads only the adapter under test')
    ap.add_argument('--max-budget-usd', type=budget, help='stop the run once its estimated spend reaches this amount (AI-CLAUDE-003); '
                    'recorded in the session record and not mentioned in the prompt. Spend can go past it')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)

    run_id = (re.sub(r'[^a-z0-9_-]+', '-', a.identity.lower()).strip('-_') or 'run') + '-' + datetime.datetime.now(
        datetime.timezone.utc).strftime('%Y%m%d%H%M%S')
    manifest = os.path.join(os.path.abspath(a.notes), f'{run_id}.manifest.jsonl')

    prompt = open(a.prompt_file, encoding='utf-8').read().rstrip() + '\n\n' + CLOCK_LINE + '\n' + cleanup_line(run_id, manifest)
    if a.offline_note:
        prompt += '\n' + a.offline_note.strip()
    if a.scratch_dir:
        a.add_dir.append(os.path.abspath(a.scratch_dir))
    cmd = ['claude', '-p', prompt, '--output-format', 'json', '--permission-mode', a.permission_mode]
    for d in a.add_dir:
        cmd += ['--add-dir', d]
    if a.model:
        cmd += ['--model', a.model]
    if a.max_budget_usd:
        cmd += ['--max-budget-usd', str(a.max_budget_usd)]
    if a.settings:
        cmd += ['--settings', a.settings]
    if a.instructions:
        if not os.path.isfile(a.instructions):
            sys.exit(f'--instructions {a.instructions} is not a file')
        cmd += ['--safe-mode', '--append-system-prompt-file', os.path.abspath(a.instructions)]
    if a.allow:
        cmd += ['--allowedTools'] + a.allow
    if a.dry_run:
        print(json.dumps({'cwd': os.path.abspath(a.worktree), 'cmd': cmd}, indent=2))
        return 0

    if a.scratch_dir and os.path.isdir(a.scratch_dir) and os.listdir(a.scratch_dir):
        sys.exit(f'--scratch-dir {a.scratch_dir} exists and is not empty')
    rc_mod = cleanup_module()
    deliverable = subprocess.run(['git', '-C', a.worktree, 'rev-parse', '--abbrev-ref', 'HEAD'],
                                 capture_output=True, text=True).stdout.strip() or None
    try:
        rc_mod.init(a.notes, a.worktree, a.target_branch, deliverable if deliverable != 'HEAD' else None,
                    a.scratch_dir, run_id)
    except ValueError as x:
        sys.exit(f'run_session.py: cannot start the run manifest: {x}')
    os.makedirs(a.notes, exist_ok=True)
    if a.scratch_dir:
        os.makedirs(a.scratch_dir, exist_ok=True)
    rec = {'identity': a.identity, 'worktree': os.path.abspath(a.worktree), 'run_id': run_id, 'manifest': manifest,
           'model': a.model, 'instructions': os.path.abspath(a.instructions) if a.instructions else None,
           'max_budget_usd': a.max_budget_usd, 'started_at': utc()}
    cleanup_path = os.path.join(a.notes, f'{a.identity}.cleanup.md')
    try:
        p = subprocess.run(cmd, cwd=a.worktree, capture_output=True, text=True)
    finally:
        rec['finished_at'] = utc()
        rec['cleanup_report'] = cleanup_path
        try:
            head, res, prune = rc_mod.reconcile(manifest, apply=False)
            text = rc_mod.report(head, res, prune, False, {'outcome': 'session ended; dry run by run_session.py'})
            rec['cleanup_left'] = sum(r[1] != 'gone' and r[0].get('role', 'temporary') == 'temporary' for r in res)
        except Exception as x:  # never lose the session record because the manifest is unreadable
            text = (f'# Cleanup report: run {run_id}\n\nReconcile FAILED: {type(x).__name__}: {x}\n\n'
                    f'Nothing was removed. Fix or inspect the manifest {manifest} by hand, then run '
                    '`run_cleanup.py reconcile` again (AI-ORCH-010).\n')
            rec['cleanup_error'] = f'{type(x).__name__}: {x}'
        with open(cleanup_path, 'w', encoding='utf-8') as f:
            f.write(text)
    if a.scratch_dir:
        rec['scratch_dir_left'] = sorted(os.listdir(a.scratch_dir)) if os.path.isdir(a.scratch_dir) else None
    rec['exit_code'] = p.returncode
    with open(os.path.join(a.notes, f'{a.identity}.raw.json'), 'w', encoding='utf-8') as f:
        f.write(p.stdout)
    try:
        out = json.loads(p.stdout)
    except json.JSONDecodeError:
        out = {}
        rec['error'] = (p.stderr or p.stdout)[-2000:]
    rec.update(result_fields(out))
    result = str(out.get('result') or '')
    report = result
    if rec['session_id']:
        longer = transcript_report(a.worktree, rec['session_id'])
        if len(longer) > len(result):
            report, rec['report_source'] = longer, 'transcript'
        else:
            rec['report_source'] = 'result'
    with open(os.path.join(a.notes, f'{a.identity}.report.md'), 'w', encoding='utf-8') as f:
        f.write(report)
    with open(os.path.join(a.notes, f'{a.identity}.session.json'), 'w', encoding='utf-8') as f:
        json.dump(rec, f, indent=2)
    print(json.dumps(rec, indent=2))
    return 0 if p.returncode == 0 and not rec.get('is_error') else 1


if __name__ == '__main__':
    sys.exit(main())
