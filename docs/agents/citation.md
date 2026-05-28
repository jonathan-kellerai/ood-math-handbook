# Citing OOD Math Handbook

How to cite this repository, and the license boundary that governs reuse.

## License boundary

The repository is **MIT licensed** (`LICENSE`), Copyright (c) 2026 Jonathan A.
Bowe. The MIT grant covers the *code and curation work*: the React
application, the build configuration, the documentation generator, and the
extracted-paper Markdown summaries.

The MIT grant does **not** relicense the 50 arXiv PDFs bundled under `papers/`
and `docs/papers/`. Each PDF keeps the rights its authors granted under
arXiv's posting agreement — some are CC-licensed, some are not. Before you
redistribute or adapt any individual paper, check that paper's arXiv abstract
page for its authoritative license. The note below the `---` in `LICENSE`
states this in full.

## Citing the dashboard

If you reference this dashboard or its corpus curation, attribute it as MIT
work by Jonathan A. Bowe. A plain-text attribution is enough:

```text
OOD Math Handbook — mathematical reference dashboard. Jonathan A. Bowe, 2026. MIT License.
```

A BibTeX entry for the dashboard as a whole:

```bibtex
@software{bowe_ood_math_handbook_2026,
  author  = {Bowe, Jonathan A.},
  title   = {OOD Math Handbook: A Mathematical Reference Dashboard},
  year    = {2026},
  license = {MIT}
}
```

Add a `url` field pointing at the published repository once the public URL is
final.

## Citing a paper in the corpus

Cite individual papers by their original publication, **not** by this
repository. Use the authoritative metadata from the paper's arXiv abstract
page — authors, title, arXiv identifier, year. This repository is a
convenience mirror, not the source of record for any paper.

## CITATION.cff

A `CITATION.cff` file at the repository root would let GitHub and Zenodo
render a "Cite this repository" widget automatically. Whether to add one is a
maintainer decision made during release setup. If it is added, it must stay in
sync with the attribution above and with `LICENSE`.
