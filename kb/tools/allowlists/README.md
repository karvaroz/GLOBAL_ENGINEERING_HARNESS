# Allowlist templates for K082 sessions (D-61)

One tool rule per line; pass each with `run_session.py --allow`. They are the forms that worked in pilot 4:

- single commands only: tool allowlists do not match `git -C <dir> …` or `cd <dir> && …`, so run commands from the session's working directory or with the tool's own directory option (`npm --prefix`, `node --test <path>`);
- `python3 -c` and `node -e` are not allowed: sessions read JSON with the Read tool;
- the verifier's throwaway worktree lives in the `--scratch-dir` directory, the only place outside the project the session may write.

Replace `<SCRATCH>` with the scratch directory and `<KB>` with the KB checkout and add the project's own test command if it differs from `npm test`.

Both templates allow `run_cleanup.py`, which records the resources a session creates and removes them at the end (AI-ORCH-008, AI-ORCH-009; D-80). `run_session.py` creates the run ID and manifest and names both in the prompt.
