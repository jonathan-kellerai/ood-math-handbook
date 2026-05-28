# Glossary — OOD Math Handbook

Load-bearing vocabulary for this repository. Definitions are extracted from the
codebase and docs; when a term is ambiguous, the cited file is authoritative.
New tracked changes that introduce vocabulary should update this file.

## OOD Math Handbook

The overall design study this repository documents — an interactive
mathematical reference dashboard backed by 50 curated arXiv papers across
10 mathematical frameworks. The repo is the *reference dashboard* for the
study, not a running RAG system. See the opening section of `README.md`.

## PaperGalaxy

The interactive 2D canvas in `src/components/PaperGalaxy.jsx`. It renders the
50 papers as a force-directed network of glowing nodes coloured by framework,
driven by a lightweight spring simulation. Hovering a node expands it and shows
a tooltip; category nodes link into the rendered paper archive. It is the
single largest client-side surface.

## Design Targets

The labelling used for the homepage stat cards in
`src/components/pages/IndexPage.jsx`. The cards state *design goals for the
production architecture* (target SLA, target P95 latency, target QPS, target
NDCG@10) — not measurements from a running system. The "Design Targets" label
was applied deliberately during an adversarial review so the numbers would not
read as live metrics. Agents must preserve that distinction.

## BYOK chat panel

"Bring your own key." The collapsible Anthropic chat assistant in
`src/components/chat/` (`ChatPanel.jsx`, `APIKeyModal.jsx`). The user supplies
their own Anthropic API key through `APIKeyModal`; `useClaudeAPI.js` streams
responses from `api.anthropic.com`. This is the only runtime network call the
app makes. It is the second largest client-side surface.

## Math-foundation framing

The framing used throughout `README.md` and the docs: the corpus is the
*mathematical foundation* beneath out-of-distribution detection and
certified-coverage problems — the math those problems are built on — rather
than a survey of OOD systems themselves. See the honest-scope note in
`AGENTS.md`.

## OOD detection

Out-of-distribution detection — recognising inputs that fall outside the
distribution a system was built for. `README.md` names it as one of the two
problem domains the corpus underpins.

## Certified-coverage problems

The second problem domain `README.md` names: guaranteeing — certifying — that
an autonomous system's behaviour is accounted for across its operating
envelope.

## The 10 mathematical frameworks

The corpus is organized into 10 frameworks, named in `README.md` and mirrored
by the directory structure under `papers/extracted/`:

1. Singular Value Thresholding (Matrix Completion)
2. Sinkhorn–Knopp / Optimal Transport
3. Persistent Homology / TDA
4. Zigzag Persistence
5. CUSUM Change Point Detection
6. Quantization-Aware Training
7. Hyperbolic Embeddings
8. Graph Neural Networks
9. Spectral Methods
10. System Optimization
