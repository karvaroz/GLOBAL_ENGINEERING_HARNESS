"""Harness notes: record a gap, wrong rule or preference found in any session, outside git.

Notes are small JSON files in an inbox (default ~/.claude/engineering-harness/inbox/). A later review
in the harness repo reads them; a review claims the notes its pack covers by moving them to inbox/claimed/<pack>/,
and handled notes move to inbox/processed/. Neither is counted as pending; `list` also shows claimed notes.

Usage:
  python3 -I kb/tools/harness_note.py add --kind gap|wrong-rule|check|tool|preference --summary TEXT
         [--rule ID] [--evidence TEXT] [--inbox DIR]
  python3 -I kb/tools/harness_note.py list [--inbox DIR]
  python3 -I kb/tools/harness_note.py status [--inbox DIR] [--today YYYY-MM-DD]
  python3 -I kb/tools/harness_note.py --self-test

`add` prints the note path (exit 2 when the note is refused: unknown kind, empty or over-long summary,
or text matching a secret pattern; the matched value is never echoed). `status` prints one reminder line
when 5 or more notes are pending or the oldest is over 14 days old, and one more when a pack folder under
claimed/ was claimed over 14 days ago, otherwise nothing; it always exits 0.
Standard library only.
"""
import argparse, contextlib, datetime, io, json, os, re, secrets, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling helper; -I does not add it
try:
    from project_common import SECRET_PATTERNS
except Exception:  # `status` must still work; `add` then refuses every note (fail secure)
    SECRET_PATTERNS = None

KINDS = ('gap', 'wrong-rule', 'check', 'tool', 'preference')
MAX_SUMMARY = 500
MAX_EVIDENCE = 2000
REMIND_COUNT = 5
REMIND_DAYS = 14
DEFAULT_INBOX = os.path.join('~', '.claude', 'engineering-harness', 'inbox')
FIELDS = ('version', 'date', 'kind', 'summary')
CONTROL = re.compile(r'[\x00-\x1f\x7f]')


def clean(value):
    """Printable form of a field: control characters become '?', so a hand-edited file cannot forge lines."""
    return CONTROL.sub('?', str(value))


def add_note(inbox, kind, summary, rule=None, evidence=None, project=None):
    """Write one note and return its path. Raises ValueError (never echoing a secret) on refusal."""
    if kind not in KINDS:
        raise ValueError(f'kind must be one of: {", ".join(KINDS)}')
    summary = (summary or '').strip()
    if not summary or len(summary) > MAX_SUMMARY:
        raise ValueError(f'summary must be 1 to {MAX_SUMMARY} characters')
    if evidence is not None and len(evidence) > MAX_EVIDENCE:
        raise ValueError(f'evidence must be at most {MAX_EVIDENCE} characters')
    for field, text in (('summary', summary), ('rule', rule or ''), ('evidence', evidence or '')):
        if CONTROL.search(text):
            raise ValueError(f'{field} contains a control character; note refused')
    if SECRET_PATTERNS is None:
        raise ValueError('secret patterns unavailable; note refused')
    if project is None:
        project = os.path.basename(os.getcwd())
    for field, text in (('summary', summary), ('evidence', evidence or ''), ('rule', rule or ''),
                        ('project', project)):
        for label, rx in SECRET_PATTERNS:
            if rx.search(text):
                raise ValueError(f'{field} looks like it contains a secret ({label}); note refused')
    now = datetime.datetime.now()
    note = {'version': 1, 'date': now.date().isoformat(), 'kind': kind, 'summary': summary, 'rule': rule,
            'evidence': evidence, 'project': project}
    inbox = os.path.expanduser(inbox)
    os.makedirs(inbox, mode=0o700, exist_ok=True)
    stem = f'{now:%Y%m%d-%H%M%S}-{secrets.token_hex(4)}'
    path = os.path.join(inbox, stem + '.json')
    tmp = os.path.join(inbox, stem + '.tmp')  # not *.json: pending() never reads it
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(note, f, indent=2)
            f.write('\n')
        os.replace(tmp, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise
    return path


def pending(inbox):
    """Pending notes (top-level *.json only), oldest first. Unrecognised files are skipped."""
    inbox = os.path.expanduser(inbox)
    notes = []
    try:
        names = sorted(os.listdir(inbox))
    except OSError:
        return notes
    for name in names:
        path = os.path.join(inbox, name)
        if not name.endswith('.json') or not os.path.isfile(path):
            continue
        try:
            with open(path, encoding='utf-8') as f:
                d = json.load(f)
            if not isinstance(d, dict) or any(k not in d for k in FIELDS):
                continue
            datetime.date.fromisoformat(d['date'])
        except (OSError, ValueError, TypeError):
            continue
        d['_path'] = path
        notes.append(d)
    return sorted(notes, key=lambda n: n['date'])


def claimed(inbox):
    """Packs holding claimed notes: (pack folder name, claim date from the folder's mtime, notes), oldest first."""
    root = os.path.join(os.path.expanduser(inbox), 'claimed')
    packs = []
    try:
        names = sorted(os.listdir(root))
    except OSError:
        return packs
    for name in names:
        path = os.path.join(root, name)
        if not os.path.isdir(path) or os.path.islink(path):
            continue
        notes = pending(path)
        if notes:
            packs.append((name, datetime.date.fromtimestamp(os.path.getmtime(path)), notes))
    return sorted(packs, key=lambda p: p[1])


def status_line(inbox, today):
    """Reminder lines, or '' when the inbox is quiet."""
    lines = []
    notes = pending(inbox)
    if notes:
        oldest = notes[0]['date']
        age = (today - datetime.date.fromisoformat(oldest)).days
        if len(notes) >= REMIND_COUNT or age > REMIND_DAYS:
            lines.append(f'Harness inbox: {len(notes)} pending notes (oldest {oldest}). '
                         'Review them in the harness repo: "review the harness inbox".')
    stale = [p for p in claimed(inbox) if (today - p[1]).days > REMIND_DAYS]
    if stale:
        count = sum(len(p[2]) for p in stale)
        lines.append(f'Harness inbox: {count} note{"" if count == 1 else "s"} claimed by undecided packs (oldest claimed {stale[0][1]}): '
                     f'{", ".join(clean(p[0]) for p in stale)}. Decide or abandon them in the harness repo.')
    return '\n'.join(lines)


def self_test():
    """Return problem strings; empty when every case behaves as specified."""
    problems = []

    def check(label, fn):
        try:
            ok = fn()
        except Exception as e:  # a case that raises is a failed case
            ok = False
            label += f' (raised {type(e).__name__})'
        if not ok:
            problems.append(label)

    def raises(fn, forbidden=None):
        try:
            fn()
        except ValueError as e:
            return forbidden is None or forbidden not in str(e)
        return False

    today = datetime.date(2026, 11, 19)
    with tempfile.TemporaryDirectory() as tmp:
        def fresh(name):
            return os.path.join(tmp, name)

        inbox = fresh('a')
        path = []
        check('add gap writes one readable file',
              lambda: (path.append(add_note(inbox, 'gap', 'missing rule', project='p')) or True)
              and len(pending(inbox)) == 1 and json.load(open(path[0]))['kind'] == 'gap')
        check('kind other refused', lambda: raises(lambda: add_note(inbox, 'other', 'x')))
        key = 'AKIA' + 'A' * 16
        check('secret refused without echo', lambda: raises(lambda: add_note(inbox, 'gap', 'k ' + key), key))
        check('secret in evidence refused', lambda: raises(lambda: add_note(inbox, 'gap', 'ok', evidence=key), key))
        for llm_key in ('sk-' + 'ant-' + 'A' * 24, 'sk-' + 'proj-' + 'B' * 24):  # D-69
            check(f'LLM API key refused ({llm_key[:6]}...)', lambda k=llm_key: raises(lambda: add_note(inbox, 'gap', 'k ' + k), k))
        check('empty summary refused', lambda: raises(lambda: add_note(inbox, 'gap', '  ')))
        check('501-character summary refused', lambda: raises(lambda: add_note(inbox, 'gap', 'x' * 501)))
        check('summary with newline refused', lambda: raises(lambda: add_note(inbox, 'gap', 'a\nb')))
        check('evidence with control char refused', lambda: raises(lambda: add_note(inbox, 'gap', 'a', evidence='x\x1b')))
        check('refused notes wrote nothing', lambda: len(pending(inbox)) == 1)
        check('note file mode is 0600', lambda: os.stat(path[0]).st_mode & 0o777 == 0o600)
        check('inbox mode is 0700', lambda: os.stat(inbox).st_mode & 0o777 == 0o700)
        check('no temp files left', lambda: not [n for n in os.listdir(inbox) if n.endswith('.tmp')])

        def cli_secret():
            cli = fresh('cli')
            with contextlib.redirect_stderr(io.StringIO()) as err:
                rc = main(['add', '--kind', 'gap', '--summary', 'k ' + key, '--inbox', cli])
            return rc == 2 and key not in err.getvalue() and not (os.path.isdir(cli) and os.listdir(cli))
        check('CLI add with secret exits 2, writes nothing', cli_secret)

        def forged():
            fg = fresh('forge')
            os.makedirs(fg)
            with open(os.path.join(fg, 'x.json'), 'w') as f:
                json.dump({'version': 1, 'date': '2026-11-19', 'kind': 'gap',
                           'summary': 'a\x1b[31m\nforged line'}, f)
            with contextlib.redirect_stdout(io.StringIO()) as out:
                rc = main(['list', '--inbox', fg])
            text = out.getvalue()
            return rc == 0 and '\x1b' not in text and len(text.splitlines()) == 1
        check('list neutralises control characters', forged)
        check('unique names', lambda: add_note(inbox, 'tool', 's') != add_note(inbox, 'tool', 's'))
        check('status with no inbox is empty', lambda: status_line(fresh('missing'), today) == '')

        bad = fresh('b')
        add_note(bad, 'gap', 'one')
        with open(os.path.join(bad, 'junk.json'), 'w') as f:
            f.write('not json')
        with open(os.path.join(bad, 'partial.json'), 'w') as f:
            f.write('{"version": 1}')
        check('bad files skipped', lambda: len(pending(bad)) == 1)

        four, five = fresh('c'), fresh('d')
        for i in range(4):
            add_note(four, 'gap', f'n{i}')
        for i in range(5):
            add_note(five, 'gap', f'n{i}')
        check('4 recent notes are quiet', lambda: status_line(four, datetime.date.today()) == '')
        check('5 notes remind', lambda: '5' in status_line(five, datetime.date.today()))

        old = fresh('e')
        add_note(old, 'gap', 'old')
        name = [n for n in os.listdir(old) if n.endswith('.json')][0]
        p = os.path.join(old, name)
        d = json.load(open(p))
        d['date'] = (today - datetime.timedelta(days=15)).isoformat()
        json.dump(d, open(p, 'w'))
        check('15-day-old note reminds', lambda: d['date'] in status_line(old, today))

        proc = fresh('f')
        add_note(proc, 'gap', 'x')
        os.makedirs(os.path.join(proc, 'processed'))
        for i in range(6):
            add_note(os.path.join(proc, 'processed'), 'gap', f'p{i}')
        check('secret in rule refused', lambda: raises(lambda: add_note(inbox, 'gap', 'ok', rule=key), key))
        check('secret in project refused', lambda: raises(lambda: add_note(inbox, 'gap', 'ok', project=key), key))

        def status_bogus():
            with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
                rc = main(['status', '--bogus'])
            return rc == 0 and out.getvalue() == ''
        check('status --bogus exits 0 silently', status_bogus)
        check('processed notes not counted', lambda: len(pending(proc)) == 1 and status_line(proc, today) == '')

        cl = fresh('g')
        pack = os.path.join(cl, 'claimed', 'inbox-x-pack')
        for i in range(6):
            add_note(pack, 'gap', f'c{i}')
        check('claimed notes not pending', lambda: pending(cl) == [] and len(claimed(cl)) == 1)
        check('fresh claim is quiet', lambda: status_line(cl, today) == '')
        then = datetime.datetime.combine(today - datetime.timedelta(days=15), datetime.time(12))
        os.utime(pack, (then.timestamp(), then.timestamp()))
        check('15-day-old claim reminds', lambda: 'inbox-x-pack' in status_line(cl, today)
              and '6 notes claimed' in status_line(cl, today))

        def list_claimed():
            with contextlib.redirect_stdout(io.StringIO()) as out:
                rc = main(['list', '--inbox', cl])
            text = out.getvalue()
            return rc == 0 and 'claimed by inbox-x-pack' in text and all(f'  gap  -  c{i}' in text for i in range(6))
        check('list shows claimed notes', list_claimed)

        sym = fresh('h')
        add_note(os.path.join(sym, 'elsewhere'), 'gap', 's0')
        os.makedirs(os.path.join(sym, 'claimed'))
        os.symlink(os.path.join(sym, 'elsewhere'), os.path.join(sym, 'claimed', 'linked-pack'))
        check('symlinked pack folder skipped', lambda: claimed(sym) == [])
    return problems


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv[:1] == ['status']:  # a reminder must never break a session: any failure is silent, exit 0
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                _main(argv)
        except BaseException:
            pass
        return 0
    return _main(argv)


def _main(argv):
    ap = argparse.ArgumentParser(description='Record and list harness notes.')
    ap.add_argument('--self-test', action='store_true')
    sub = ap.add_subparsers(dest='cmd')
    add = sub.add_parser('add')
    add.add_argument('--kind', required=True, choices=KINDS)
    add.add_argument('--summary', required=True)
    add.add_argument('--rule')
    add.add_argument('--evidence')
    for name in ('add', 'list', 'status'):
        sp = add if name == 'add' else sub.add_parser(name)
        sp.add_argument('--inbox', default=DEFAULT_INBOX)
    sub.choices['status'].add_argument('--today')
    args = ap.parse_args(argv)
    if args.self_test:
        problems = self_test()
        for p in problems:
            print(p)
        return 1 if problems else 0
    if args.cmd == 'status':  # a reminder must never break a session
        try:
            today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()
            line = status_line(args.inbox, today)
            if line:
                print(line)
        except Exception:
            pass
        return 0
    if args.cmd == 'add':
        try:
            print(add_note(args.inbox, args.kind, args.summary, args.rule, args.evidence))
        except ValueError as e:
            print(f'refused: {e}', file=sys.stderr)
            return 2
        return 0
    if args.cmd == 'list':
        for n in pending(args.inbox):
            print(f"{clean(n['date'])}  {clean(n['kind'])}  {clean(n.get('rule') or '-')}  {clean(n['summary'])}")
        for name, day, notes in claimed(args.inbox):
            print(f'claimed by {clean(name)} on {day}:')
            for n in notes:
                print(f"  {clean(n['date'])}  {clean(n['kind'])}  {clean(n.get('rule') or '-')}  {clean(n['summary'])}")
        return 0
    ap.print_usage(sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main())
