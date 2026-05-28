# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Changed

### Fixed

---

## [0.1.0] - 2026-05-28

### Changed

- **Repository scope narrowed to documentation only.** Removed the Vite React SPA, Python+Jinja2 docs-generator, generated HTML outputs (`docs/papers/`, `public/`, `dist/`), and all JS/CSS/HTML lint tooling (`biome.json`, `tsconfig.json`, `tailwind.config.js`, `postcss.config.js`, `vite.config.js`, `package.json`, `index.html`, `.htmlvalidate.json`, `.prettierrc.yaml`, `.stylelintrc.yaml`, `.remarkrc.yaml`, `DEPLOYMENT_SUMMARY.md`). Repository now holds the curated arXiv paper corpus + planned formal handbook only.

### Added

- `HANDBOOK.md` — whitepaper synthesizing 10 OOD-detection-relevant mathematical frameworks from the 50-paper corpus into a single ~16,000-word document. Resolves the public-release blocker.
- CITATION.cff (cff-version 1.2.0) for academic citation metadata.
- CONTRIBUTING.md extracted from AGENTS.md conventions.

### Removed

- React SPA (`src/`), Python docs-generator (`docs-generator/`), generated HTML (`docs/papers/`, `docs/screenshots/`), Vite static assets (`public/`), Jinja2 template tooling.
- `papers/KNOWLEDGE_EXPLORER_GUIDE.md` and `papers/batch_explorer.sh` (referenced the removed tooling).

### Kept

- 50 arXiv PDF originals in `papers/*.pdf`.
- 51 markdown paper summaries in `papers/extracted/**/*.md`.
- Paper-extraction utilities: `papers/batch_process_papers.py`, `papers/extract_papers.py` (ruff + mypy clean).
- OSS metadata: LICENSE, CITATION.cff, CHANGELOG.md, CONTRIBUTING.md, AGENTS.md, CLAUDE.md.

### Known issues

- Several Markdown summary bodies under `papers/extracted/` contain content from unrelated papers — an artifact of the PDF extraction pipeline. Affected frameworks: hyperbolic-embeddings (§7), graph-neural-networks (§8), spectral-methods (§9), and partial issues in quantization (§6) and system-optimization (§10). Per-paper claims in those handbook sections are anchored on arXiv IDs and `short_title` fields only; mathematical content is drawn from canonical first-principles treatments. Corpus re-extraction planned for v0.2.0.
- YAML `title:` and `year:` fields in several summaries carry OCR artifacts. arXiv IDs and `arxiv_id:` fields are canonical and remain authoritative.

## [3.1.2] — 2026-05-20

### Fixed

- **Paper-count correction:** README previously claimed "50 curated papers across 11
  mathematical frameworks." The actual curated catalog is **50 PDFs across 10 active
  mathematical frameworks** (Neural Architecture Search was named in the category
  list but has no PDFs and has been removed from the claim).
- **WCAG 1.3.1 heading hierarchy:** 11 page components used `<h4>`/`<h5>` where
  `<h3>`/`<h4>` belong, skipping heading levels. Threaded an explicit
  `headingLevel="h2"` prop through `ContentCard` so every section's heading rank
  is contiguous and descends without gaps.

### Changed

- **Pre-publish sanitization for public-visibility flip:**
  - Replaced template `.github/CODEOWNERS` (referenced ~14 nonexistent
    `@jonathan-kellerai/*` teams and paths that do not exist in this repo) with a
    minimal single-maintainer owner map.
  - Rewrote `.github/SECURITY.md` reporting flow from a private email contact to
    the GitHub Security Advisory mechanism.
  - Removed Vercel team identifier from README operational notes.
  - Sanitized internal product code-name references in `docs/PRD-super-rag-transformation.md`,
    `docs/TRD-super-rag-transformation.md`, and `DEPLOYMENT_SUMMARY.md` —
    renamed to `ood-math-handbook` terminology as appropriate;
    removed absolute filesystem paths.
  - Stripped vestigial branding headers from `.github/workflows/ci.yml` and
    `docs/papers/assets/night-ops-theme.css`.
  - Cleared pre-existing biome lint debt in 4 page components
    (`EmbeddingResearchPage`, `Neo4jGraphPage`, `PineconeVectorPage`,
    `ReferencesPage`): snake_case object keys coupled to `DataTable` column-key
    strings (`latency_p50/p95`, `use_case`) renamed in lockstep with their
    column definitions; array-index React keys replaced with stable
    identifier-based keys; unused imports removed.

### Added

- **MIT License** with a note clarifying that the 50 redistributed arXiv PDFs
  under `docs/papers/` and `papers/` retain their original arXiv author
  licenses and are not relicensed by the MIT notice.
- **This CHANGELOG**, recording the audit trail for the v3.1.2 corrections.

### Removed

- the project-branded developer-config tree (`.claude/` schemas and skills,
  `.beads/redirect` pointer) — not relevant to a public reader of a
  mathematical reference dashboard.

## [3.0.0 — 3.1.2] — pre-public history (summary)

The repository was developed iteratively between v3.0 and v3.1.2 under private
visibility.
This section is a one-block summary in lieu of per-commit entries because the
commit history was rewritten before public release (see Notes below).

### Highlights

- **v3.0:** Initial React 18 + Vite 4 + React Router 7 SPA scaffolding;
  PaperGalaxy interactive canvas; BYOK Anthropic chat panel with API-key
  context.
- **v3.1:** Curated 50-paper catalog across 10 active mathematical frameworks
  (change-point detection, persistent homology, optimal transport, quantization,
  spectral methods, hyperbolic embeddings, graph neural networks, matrix
  completion, system optimization, zigzag persistence); Tailwind night-ops theme.
- **v3.1.0–v3.1.1:** Accessibility audit and remediation pass — WCAG 1.3.1
  heading hierarchy, WCAG 2.1.1 keyboard navigation on the PaperGalaxy canvas,
  focus-visible ring system, ARIA labelling across the chat surface, role=img
  on ASCII diagrams, navigation landmark + aria-current, focus trap on the
  API-key modal.
- **Performance:** route-level code splitting (vendor/router/icons/react
  chunks); production bundle gzip totals visible in `npm run build` output.

### Notes

Commit history prior to v3.1.2 was rewritten with `git-filter-repo` before
this repository's first public release to strip transient internal-org
artifacts (a Vercel team identifier in build notes, an internal product
code name) that were never user-visible.
The current `git log` is the public history.
No code semantics were altered by the rewrite — only metadata-shaped strings
in commit bodies and the names of deleted internal configuration directories
were redacted.
