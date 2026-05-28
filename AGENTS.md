# AGENTS.md — OOD Math Handbook

This repository is a **documentation-only** mathematical reference corpus:
50 arXiv PDFs, 51 Markdown paper summaries, and a forthcoming formal handbook
(`HANDBOOK.md`).
There is no frontend, no build system, and no server.
**Humans read [README.md](README.md); coding agents start here.**
Claude Code reads [CLAUDE.md](CLAUDE.md), which imports this file.

## What this repo IS

- A **curated arXiv corpus** — 50 PDFs in `papers/`, organized into 10
  mathematical frameworks.
- **Structured Markdown summaries** — 51 files in `papers/extracted/`, one per
  paper plus a master index.
- **Two Python maintenance utilities** — `papers/extract_papers.py` and
  `papers/batch_process_papers.py` for adding papers to the corpus.
- **A forthcoming formal handbook** — `HANDBOOK.md`, a structured mathematical
  whitepaper integrating the corpus; not yet authored; blocks public push.

## What this repo IS NOT

- **Not a frontend project.** There is no `src/`, no `package.json`, no React,
  no Vite, no Jinja renderer. Do not add any of these.
- **Not a metrics dashboard.** Do not invent benchmark claims or production
  characteristics.
- **Not a literature survey of OOD detection.** The corpus covers the
  *mathematical foundations* those problems are built on; three of the 50 papers
  are not directly about OOD detection. Do not overstate the linkage.

## File layout — what to read for which question

| You want to... | Read |
|---|---|
| Understand the corpus at a glance | `papers/extracted/index.md` |
| Read a paper summary | `papers/extracted/<framework>/<arxiv-id>.md` |
| Add a paper to the corpus | `papers/extract_papers.py`, then `papers/batch_process_papers.py` |
| Understand project history | `CHANGELOG.md` |
| Check citation/license rules | `docs/agents/citation.md` |
| Understand contribution conventions | `docs/agents/conventions.md` |

## Reading order for a fresh agent

1. `README.md` — one-page orientation and status
2. `CHANGELOG.md` — recent changes and scope decisions
3. `papers/extracted/index.md` — master index of all 50 papers
4. `papers/extracted/<framework>/` — summaries for the framework you are working in
5. `papers/extract_papers.py` — if adding or updating papers

## Conventions agents must follow

- **Default branch is `main`.** Never use `master`.
- **Conventional Commits**, enforced by `commitlint.config.js` through lefthook.
  Format: `<type>(<scope>): <ISSUE-KEY> <subject>`.
  - Types: `build`, `chore`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`,
    `test`.
  - Subject is lowercase; full header ≤100 characters; no all-caps tokens in
    the subject (`WCAG`, `PDF`, and similar fail the `subject-case` rule).
  - An issue key is required — Linear/Jira (`OPS-215`) or beads (`cobol-ux8`).
    Use a `MINOR:` prefix for trivial changes with no key.
  - The body explains *why* in ≥20 characters, unless the type is `docs` or the
    subject uses the `MINOR:` prefix.
- **Branch naming:** `<type>/<kebab-description>` — see
  [`docs/agents/conventions.md`](docs/agents/conventions.md) for the exact
  pattern enforced by lefthook and CI.
- **PRs are required** for any changes under `papers/`, root metadata files
  (`CITATION.cff`, `CHANGELOG.md`, `CONTRIBUTING.md`), and `HANDBOOK.md` once
  it exists. Files matched by `.gitignore` are staging-only and may be edited
  directly.
- **Never delete a tracked file** without explicit maintainer permission.
- **Do not bypass hooks** with `--no-verify`.

## Scope note for agents drafting HANDBOOK.md

`HANDBOOK.md` is the primary deliverable. It is a formal mathematical whitepaper
that integrates the 50-paper corpus into a unified reference for OOD detection
and certified-coverage problems. Content agents working on it should read all
relevant summaries in `papers/extracted/` before drafting any section, and
must not claim the corpus proves production system performance.

## Tier-2 references

- [`docs/agents/conventions.md`](docs/agents/conventions.md) — full Conventional
  Commits spec, lefthook stages, branch naming.
- [`docs/agents/citation.md`](docs/agents/citation.md) — MIT attribution plus
  per-arXiv-paper license caveat.
- [`docs/agents/glossary.md`](docs/agents/glossary.md) — load-bearing vocabulary.
