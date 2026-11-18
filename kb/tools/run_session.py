"""Run one harness session as a headless Claude Code CLI session and record it (D-48, D-49 A6).

Records what pilots 2 and 3 had to write by hand: the CLI's session_id, start and end times from the
clock (UTC), duration, cost, turns and permission denials. It also saves the session's final report,
taking it from the session transcript when the JSON result holds only a short last message (a session
that used background agents or scheduled wake-ups).

Usage:
  python3 -I kb/tools/run_session.py --worktree DIR --identity pilot4-session-1 --prompt-file PROMPT.md \\
      --notes DIR [--add-dir KB_DIR] [--allow TOOL ...] [--permission-mode default] [--settings JSON]
      [--scratch-dir DIR] [--offline-note TEXT] [--dry-run]

Allowlist templates for K082 roles: kb/tools/allowlists/ (pass each line with --allow).

Writes to --notes (keep it outside the repository; results may be confidential):
  <identity>.session.json   session record
  <identity>.report.md      final report
  <identity>.raw.json       the CLI's JSON output
The session's prompt should name its identity; the runner adds a line asking the session to take times
from the clock (AI-LLMSEC-008 note, D-49).
"""
import argparse, datetime, json, os, subprocess, sys

CLOCK_LINE = ('Take every time you record from the clock (run `date -u +%FT%TZ`); never write an estimated time. '
              'The harness records this session\'s identity and start and end times itself.')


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


def main():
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
    ap.add_argument('--settings', help='settings file or JSON for this session only, e.g. \'{"disableAllHooks": true}\' when a user-level hook rewrites commands (pilot 4)')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    prompt = open(a.prompt_file, encoding='utf-8').read().rstrip() + '\n\n' + CLOCK_LINE
    if a.offline_note:
        prompt += '\n' + a.offline_note.strip()
    if a.scratch_dir:
        a.add_dir.append(os.path.abspath(a.scratch_dir))
    cmd = ['claude', '-p', prompt, '--output-format', 'json', '--permission-mode', a.permission_mode]
    for d in a.add_dir:
        cmd += ['--add-dir', d]
    if a.settings:
        cmd += ['--settings', a.settings]
    if a.allow:
        cmd += ['--allowedTools'] + a.allow
    if a.dry_run:
        print(json.dumps({'cwd': os.path.abspath(a.worktree), 'cmd': cmd}, indent=2))
        return 0

    os.makedirs(a.notes, exist_ok=True)
    if a.scratch_dir:
        if os.path.isdir(a.scratch_dir) and os.listdir(a.scratch_dir):
            sys.exit(f'--scratch-dir {a.scratch_dir} exists and is not empty')
        os.makedirs(a.scratch_dir, exist_ok=True)
    rec = {'identity': a.identity, 'worktree': os.path.abspath(a.worktree), 'started_at': utc()}
    p = subprocess.run(cmd, cwd=a.worktree, capture_output=True, text=True)
    rec['finished_at'] = utc()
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
    denials = out.get('permission_denials') or []
    rec.update({
        'session_id': out.get('session_id'),
        'is_error': out.get('is_error'),
        'num_turns': out.get('num_turns'),
        'duration_ms': out.get('duration_ms'),
        'total_cost_usd': out.get('total_cost_usd'),
        'permission_denials': len(denials),
        'denied_tools': sorted({d.get('tool_name', '?') for d in denials}),
    })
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
