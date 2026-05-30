@AGENTS.md

Read `papers/extracted/index.md` first for corpus orientation.
Use semantic search for cross-cutting questions; prefer partial-snippet edits over full file rewrites.

## Claude-specific notes

- This is a **documentation-only corpus** — no frontend, no build system, no server.
  Do not add `src/`, `package.json`, a renderer, or any build tooling.
- The only executable code is two Python maintenance utilities:
  `papers/extract_papers.py` and `papers/batch_process_papers.py`.
  Their test suite runs via the `test-python` pre-push hook in `lefthook.yml`.
- Verification is lint/policy-based:
  `markdownlint-cli2` for all Markdown files;
  `opa check`, `opa test`, and `opa eval` for policies under `conformance/`.
- Skills: use `writing-clearly-and-concisely` for human-facing prose and
  `human-writing` for tone passes; use `keller-pr-review` for PR review.
  Do not use `general-purpose` agents — they are blocked by a main-chat guard.
- `MANIFEST.md` and `artifacts/` are gitignored staging audit trails.
  Never stage them.
  The `.gitignore` boundary divides publishable files from staging files.
