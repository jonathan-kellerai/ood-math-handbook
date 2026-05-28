# Conventions — OOD Math Handbook

The contribution rules agents and contributors follow. `AGENTS.md` is the
canonical summary; this file is the detail. When a convention changes, change
it here and in `AGENTS.md` first, then propagate.

## Commit messages

Commits follow Conventional Commits with a required issue key, enforced by
`commitlint.config.js` through the lefthook `commit-msg` hook.

Format:

```text
<type>(<scope>): <ISSUE-KEY> <subject>

<body>
```

- **Type** — one of `build`, `chore`, `ci`, `docs`, `feat`, `fix`, `perf`,
  `refactor`, `test`. Lowercase.
- **Scope** — optional, lowercase. An unlisted scope only warns; it does not
  fail the commit.
- **Issue key** — required. Linear/Jira shape `[A-Z]{2,}-\d+` (e.g. `OPS-215`)
  or beads shape `[a-zA-Z]{2,}-[a-z0-9]{2,}` (e.g. `cobol-ux8`). For a trivial
  change with no issue, use a `MINOR:` prefix instead.
- **Subject** — lowercase, no trailing period; the full header is ≤100
  characters.
- **Body** — required, ≥20 characters, explaining *why*. Exempt: the `docs`
  type and `MINOR:`-prefixed commits.

**Case escape hatch:** commitlint skips case rules for any commit message that
contains backtick-quoted text. To keep an unavoidable capitalised token
(`README`, `WCAG`, `PDF`), wrap it in backticks — otherwise lowercase it.

### Passing examples

```text
feat: OPS-215 initial public release — ood-math-handbook v3.1.2
docs: OPS-254 add agent onboarding files
fix(ui): OPS-261 correct papergalaxy node hover offset
MINOR: bump copyright year
```

### Failing examples

```text
feat: add WCAG AA contrast tokens
  fails — no issue key; WCAG/AA break subject-case (lowercase or backtick them)

Update the readme.
  fails — no type; "Update" breaks subject-case; trailing period

fix: OPS-9 patch hover
  fails — body missing (a fix needs a >=20-char body explaining why)
```

## Branch names

The lefthook `branch-naming` stage enforces:

```text
<type>/<ISSUE-KEY>-<description>
```

- `type` — `build`, `bugfix`, `chore`, `ci`, `docs`, `feat`, `feature`, `fix`,
  `hotfix`, `improvement`, `perf`, `refactor`, or `test`.
- `ISSUE-KEY` — uppercase, e.g. `OPS-261`. Required.
- `description` — optional, lowercase kebab-case.

Example: `feat/OPS-261-papergalaxy-hover`. `main` is exempt.

## The lefthook pre-commit pipeline

`lefthook.yml` runs these stages in parallel on staged files before each
commit. Each stage is glob-scoped and is skipped when no staged file matches:

- `block-ds-store` — rejects `.DS_Store`
- `typecheck` — `tsc --noEmit` for `.ts`/`.tsx`
- `biome` — JS / TS / JSON lint and format
- `ruff-lint`, `ruff-format`, `mypy` — Python lint, format, type-check
- `djlint-format`, `djlint-lint`, `html-validate` — HTML and Jinja templates
- `yamllint`, `prettier-yaml` — YAML
- `stylelint`, `prettier-css` — CSS
- `markdownlint-fix`, `markdownlint` — Markdown
- `gitleaks` — secret detection
- `ast-grep` — structural pattern scan
- `skill-frontmatter`, `agent-frontmatter` — frontmatter validation

The `commit-msg` hook runs `commitlint` and `branch-naming`; `pre-push` runs
the JS and Python test stages. Do not bypass any of this with `--no-verify`.

## Citations

- **Internal references** — cite code as `path/to/file.ext:line` (e.g.
  `src/components/PaperGalaxy.jsx:42`). State the absence of something by
  citing where you looked.
- **External references** — cite arXiv papers with full bibliographic detail.
  See [`citation.md`](citation.md).
- **Design docs** — when a change alters a decision recorded under `docs/`,
  describe the change in the PR body and update the doc in the same PR. Do not
  let code and docs diverge silently.
