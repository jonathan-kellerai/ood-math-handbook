# Repository conventions for LLM-assisted development

@AGENTS.md

Project conventions for LLM-assisted development on this codebase:

- Prefer partial-snippet editing (e.g. apply-style tools) over full file rewrites.
- For broad orientation, use semantic search tools rather than keyword grep.
  Good queries: "where is the chat panel wired up", "how does the API key context propagate", "where does PaperGalaxy render the canvas".
- The interactive PaperGalaxy canvas in `src/components/PaperGalaxy.jsx` and the
  BYOK Anthropic chat panel in `src/components/chat/` are the two largest
  client-side surfaces; treat them as orientation anchors.

## Claude-specific notes

- `AGENTS.md` (imported above) is the shared agent contract — conventions,
  file layout, and the Tier-2 docs under `docs/agents/`. Read it first.
- This is a **static SPA**. Do not run `cargo`, `python -m`, or backend-style
  commands. The only build/run commands are `npm run dev` and `npm run build`.
- Skills: use `writing-clearly-and-concisely` for human-facing prose and
  `human-writing` for tone passes; use `keller-pr-review` for PR review. Do
  not use `general-purpose` agents — they are blocked by a main-chat guard.
- `MANIFEST.md` and `artifacts/` are gitignored audit trails. Never stage
  them. The `.gitignore` boundary divides publishable files from staging files.
