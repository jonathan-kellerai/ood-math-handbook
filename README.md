# OOD Math Handbook

A curated mathematical reference corpus for out-of-distribution detection and
certified-coverage problems in autonomous systems.
The corpus is a **mathematical-foundations** selection — the math those problems
are built on — not a literature survey of OOD detection itself.
Do not overstate the linkage when citing this work.

The formal handbook (a structured mathematical whitepaper integrating the corpus
into a unified reference) is in progress and will be published here as
`HANDBOOK.md` when complete.
That document is a hard prerequisite for any public push of this repo.

## Corpus

50 arXiv PDFs and 51 Markdown summaries organized across 10 mathematical
frameworks:

| Framework | Summaries |
|---|---|
| Change-point detection | 4 |
| Graph neural networks | 5 |
| Hyperbolic embeddings | 5 |
| Matrix completion | 3 |
| Optimal transport | 3 |
| Persistent homology | 5 |
| Quantization | 6 |
| Spectral methods | 3 |
| System optimization | 11 |
| Zigzag persistence | 4 |

The `papers/extracted/index.md` file is the master index with one-line
descriptions and arXiv IDs for every paper in the corpus.

## Contents

```text
ood-math-handbook/
├── papers/
│   ├── *.pdf                    # 50 arXiv originals
│   ├── extracted/
│   │   ├── index.md             # Master index — start here
│   │   └── <framework>/
│   │       └── <arxiv-id>.md    # Per-paper structured summary
│   ├── batch_process_papers.py  # Batch extraction utility
│   └── extract_papers.py        # Single-paper extraction utility
├── HANDBOOK.md                  # Forthcoming — formal whitepaper
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CITATION.cff
└── LICENSE
```

## Status

| Item | Status |
|---|---|
| arXiv PDF corpus | Complete — 50 papers |
| Markdown summaries | Complete — 51 files (50 papers + index) |
| Formal handbook (`HANDBOOK.md`) | In progress — not yet authored |
| Public push | Blocked on `HANDBOOK.md` |

The Python utilities (`papers/batch_process_papers.py`,
`papers/extract_papers.py`) are functional maintenance scripts for adding
papers to the corpus.
They are not part of the handbook deliverable itself.

## License

MIT — see [`LICENSE`](LICENSE).
Per-paper arXiv content carries individual paper licenses;
see [`docs/agents/citation.md`](docs/agents/citation.md) for the caveat.

## Citation

See [`CITATION.cff`](CITATION.cff) for the machine-readable citation record.

---

Agents reading this repo start at [AGENTS.md](AGENTS.md).
Claude Code users: see [CLAUDE.md](CLAUDE.md), which imports `AGENTS.md`.

## For agents

See [AGENTS.md](AGENTS.md).
