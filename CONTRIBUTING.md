# Contributing to OOD Math Handbook

Conventions here are derived from [AGENTS.md](AGENTS.md), which is the canonical source.
When a convention changes it changes there first.

## How to contribute

**Issues welcome for:**

- Bug reports against the SPA or static-site generator
- Corrections to extracted paper Markdown in `papers/extracted/`
- Documentation improvements in `docs/`

**PRs are required** for any change to publishable paths: `src/`, `docs/`, `public/`, `papers/`, or root config files.
Files matched by `.gitignore` are staging-only and may be edited directly.
The `.gitignore` boundary is the human-vs-staging divider.

Never delete a tracked file without explicit maintainer permission.

## Branch naming

Pattern: `<type>/<kebab-description>`

The `type` must be one of the Conventional Commits types listed below.
The full pattern is enforced by the lefthook `branch-naming` stage and CI.
See [`docs/agents/conventions.md`](docs/agents/conventions.md) for the exact regex.

Examples:

- `feat/galaxy-zoom-controls`
- `fix/citation-tooltip-overflow`
- `docs/update-paper-index`

Default branch is `main`. Never use `master`.

## Commit message format

Format: `<type>(<scope>): <ISSUE-KEY> <subject>`

Enforced locally by `commitlint.config.js` through lefthook.

**Types:** `build`, `chore`, `ci`, `docs`, `feat`, `fix`, `perf`, `refactor`, `test`

**Subject rules:**

- Lowercase; no all-caps tokens (`WCAG`, `PDF`, and similar fail the `subject-case` rule)
- Full header ≤ 100 characters

**Issue key:**

- Required — Linear/Jira style (`OPS-215`) or beads-style (`cobol-ux8`)
- Use a `MINOR:` prefix for trivial changes with no tracking key

**Body:**

- Explains *why* in ≥ 20 characters
- May be omitted when the type is `docs` or the subject uses the `MINOR:` prefix

## Pull request checklist

Before opening a PR:

- [ ] `npm run build` completes without errors
- [ ] lefthook pre-commit pipeline passes — do not bypass with `--no-verify`
- [ ] Commit messages conform to the format above
- [ ] Branch name follows the `<type>/<kebab-description>` pattern
- [ ] No tracked files deleted without maintainer sign-off

## Scope clarifications

This repo is a React 18 + Vite 4 SPA and a curated mathematical-foundations corpus — not a backend, not a vector database, and not a production retrieval system.
The homepage stat cards are **Design Targets** (aspirational), not live measurements.

See [AGENTS.md](AGENTS.md) for the full scope definition, including what this repo IS and IS NOT.
