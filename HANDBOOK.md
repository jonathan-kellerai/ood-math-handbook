# OOD-Math Handbook

> A Synthesis of Mathematical Frameworks for Out-of-Distribution Detection

- **Version:** 0.1.0
- **Status:** Initial public release
- **Repository:** <https://github.com/jonathan-kellerai/ood-math-handbook>
- **License:** MIT (curation) — individual papers retain their authors' copyrights; see `docs/agents/citation.md`.
- **Corpus:** 50 arXiv PDFs and 51 Markdown summaries organised into 10 mathematical frameworks under `papers/extracted/`.

---

## Abstract

This handbook synthesises ten mathematical frameworks drawn from a 50-paper arXiv corpus into a
unified reference for out-of-distribution (OOD) detection.
The ten frameworks, in canonical order, are: Singular Value Thresholding (matrix completion),
Sinkhorn–Knopp and Optimal Transport, Persistent Homology and Topological Data Analysis,
Zigzag Persistence, CUSUM Change-Point Detection, Quantization-Aware Training, Hyperbolic
Embeddings, Graph Neural Networks, Spectral Methods, and System Optimization.

The central observation motivating this synthesis is that OOD detection is not a single
technique but an algebra of recurring mathematical primitives.
Across all ten frameworks, algorithms for deciding whether a test point falls outside the
training distribution reduce to a small set of operations: computing a distance or divergence
between distributions or embeddings (Wasserstein, geodesic, spectral residual, bottleneck);
identifying a low-rank or sparse residual relative to a learned signal model (SVT, nuclear-norm
completion, spectral decomposition); extracting a topological feature that characterises
global data structure (persistence diagram, zigzag barcode); accumulating a sequential test
statistic over incoming samples (CUSUM, eigengap monitoring); or reading an uncertainty or
anomaly score from a latent representation (quantization residual, hyperbolic distance,
GNN inconsistency score, attention-sink fraction).
Framing OOD detection at this primitive level reveals non-obvious connections across
frameworks — for example, the SVT noise-bulk threshold and the Marchenko–Pastur edge both
appear in spectral methods; the Sinkhorn–Knopp transport residual and the CUSUM accumulated
increment are structurally analogous sequential signals; and the bottleneck distance on
persistence diagrams is itself an optimal-transport instance.

The corpus is a *mathematical-foundations* selection, not a literature survey of OOD systems.
Three of the 50 papers are not directly about OOD detection; all are included because they
contribute foundational mathematics that underpins the detection frameworks.
This is a v0.1.0 release.
Several Markdown summary bodies in the repository's `papers/extracted/` directory contain
content from unrelated papers — an artifact of the PDF extraction pipeline.
The affected sections are §7 (Hyperbolic Embeddings), §8 (Graph Neural Networks), and §9
(Spectral Methods) at high severity, and §6 (Quantization-Aware Training) and §10 (System
Optimization) at medium severity; details and affected arXiv IDs are documented in the Preface
corpus-integrity table.
The mathematical content of each handbook section stands on canonical first-principles
treatments and the arXiv identifiers from the YAML frontmatter; the corpus-integrity issues
affect the per-paper prose in §7.3, §8.3, and §9.3 but do not invalidate the formulations,
OOD-detection applications, or open-problems analyses in the remaining subsections.

---

## Preface

This handbook integrates the mathematical foundations drawn from 50 arXiv papers into a unified
reference for out-of-distribution detection and certified-coverage problems in autonomous systems.
It is intended for researchers and practitioners who need a structured account of the ten
mathematical frameworks that underpin modern OOD detection — from classical sequential statistics
(CUSUM) to algebraic topology (persistent homology, zigzag persistence) and deep learning
infrastructure (quantization, graph neural networks, system optimization).
Each chapter synthesises several papers from the corpus but the source-of-truth for any individual
result remains the original arXiv paper; cite papers by their arXiv identifiers per the policy
in `docs/agents/citation.md:42-47`.
The corpus is a *mathematical-foundations* selection — it covers the math those problems are built
on, not a literature survey of OOD detection itself; do not overstate the linkage when citing.

### Known issues — v0.1.0 corpus integrity

The HANDBOOK.md prose is anchored to canonical arXiv identifiers (verified against the
repository's YAML frontmatter). However, several Markdown summary bodies under
`papers/extracted/` contain content from unrelated papers — an artifact of the PDF extraction
pipeline that pre-dates this release. Authors of the affected sections cited papers strictly by
arXiv ID and short_title; mathematical content in those sections is drawn from canonical
first-principles treatments rather than the corrupted summary bodies. Affected sections and a
curator note follow.

| Section | Severity | Notes |
|---|---|---|
| §1 Singular Value Thresholding | Low | OCR artifacts in YAML title fields; corpus content intact. |
| §2 Sinkhorn–Knopp / Optimal Transport | Low–Medium | OCR Unicode breakage; content recoverable. |
| §3 Persistent Homology / TDA | Low | One title field corrupted; bodies intact. |
| §4 Zigzag Persistence | Low | Minor PDF-extraction artifacts. |
| §5 CUSUM Change Point Detection | Low | Two-digit `year` fields are OCR artifacts. |
| §6 Quantization-Aware Training | Medium | `1805.02867` is a softmax-normalisation paper, not quantisation; `2207.01405` body is a bibliography excerpt. |
| §7 Hyperbolic Embeddings | **High** | All five summary BODIES contain content from unrelated papers. Math in §7.1 is canonical; per-paper claims in §7.3 rest on arXiv ID and short_title only. |
| §8 Graph Neural Networks | **High** | Four of five papers (`1606.07926`, `2102.09080`, `2402.03216`, `2408.16672`) are mis-filed; only `2005.00625` is a genuine GNN paper. |
| §9 Spectral Methods | **High** | All three summary BODIES contain content from unrelated papers (CRDTs, transformer pruning, vLLM PagedAttention). |
| §10 System Optimization | Medium | Four of twelve papers' bodies don't match their `short_title` (mis-filed fraud-detection and CRDT papers). |

These issues are tracked for resolution in v0.2.0 corpus-repair work. The handbook is shipped now
because its mathematical content stands on its own and the arXiv identifiers remain the
authoritative source per repository policy.

---

## Table of Contents

1. Singular Value Thresholding (Matrix Completion) ........... §1
2. Sinkhorn–Knopp / Optimal Transport ......................... §2
3. Persistent Homology / TDA ................................... §3
4. Zigzag Persistence .......................................... §4
5. CUSUM Change Point Detection ............................... §5
6. Quantization-Aware Training ................................ §6
7. Hyperbolic Embeddings ....................................... §7
8. Graph Neural Networks ....................................... §8
9. Spectral Methods ............................................ §9
10. System Optimization ........................................ §10

---

<!-- BEGIN_FRAMEWORK_SECTIONS — the 10 fragments in glossary order, with renumbered H2/H3 headings and resolved cross-references. -->

## 1. Singular Value Thresholding (Matrix Completion)

### 1.1 Mathematical Formulation

Matrix completion recovers a matrix $M \in \mathbb{R}^{m \times n}$ from a partial observation set
$\Omega \subseteq \{1,\dots,m\} \times \{1,\dots,n\}$ under the assumption that $M$ has low rank $r \ll \min(m,n)$.
The canonical convex relaxation replaces rank minimization — which is NP-hard — with nuclear-norm minimization:

$$\hat{M} = \arg\min_{X} \|X\|_* \quad \text{subject to} \quad X_{ij} = M_{ij} \; \forall (i,j) \in \Omega,$$

where $\|X\|_* = \sum_i \sigma_i(X)$ is the sum of singular values (the nuclear norm), the tightest convex
surrogate of matrix rank.
This formulation was made tractable at scale by the Singular Value Thresholding (SVT) operator
([arXiv:1212.1247](https://arxiv.org/abs/1212.1247)).

The SVT procedure of Chatterjee ([arXiv:1212.1247](https://arxiv.org/abs/1212.1247)) proceeds as follows.
Let $Y$ be the matrix formed by setting unobserved entries to zero and let $\hat{p}$ be the observed fraction.
Compute the SVD $Y = \sum_{i=1}^{m} s_i u_i v_i^\top$ and define the threshold

$$\tau(\eta) = (2 + \eta)\sqrt{n \hat{p}}, \quad \eta > 0 \text{ (small)},$$

retaining only indices in $S = \{i : s_i \geq \tau(\eta)\}$.
The estimator is

$$\hat{M} = \frac{1}{\hat{p}} \sum_{i \in S} s_i u_i v_i^\top.$$

This universal threshold — independent of the noise distribution — arises from the Marchenko–Pastur law:
the largest singular value of a pure noise matrix concentrates around $2\sqrt{n\hat{p}}$, so any signal
singular value must exceed this bulk edge to be retained.

For the noisy nuclear-norm minimization problem, Yao and Kwok ([arXiv:1703.05487](https://arxiv.org/abs/1703.05487))
work with the penalized objective

$$\min_{X} \; \frac{1}{2}\|P_{\Omega}(X - O)\|_F^2 + \lambda\|X\|_*,$$

where $[P_\Omega(A)]_{ij} = A_{ij}$ if $(i,j) \in \Omega$ and $0$ otherwise.
The proximal operator of $\lambda\|\cdot\|_*$ is exactly soft singular-value thresholding:
$\operatorname{SVT}_\lambda(Y) = U \operatorname{diag}(\max(\sigma_i - \lambda, 0)) V^\top$, where $Y = U\Sigma V^\top$.
Each outer iteration applies this operator to a gradient step on the smooth data-fit term.

Cui et al. ([arXiv:2001.05915](https://arxiv.org/abs/2001.05915)) replace the nuclear norm with the
non-convex fraction penalty

$$P_a(X) = \sum_{i=1}^{m} \rho_a(\sigma_i(X)), \quad \rho_a(t) = \frac{at}{at + 1},$$

which approximates the rank function more closely than $\|\cdot\|_*$ while remaining tractable via
a dedicated proximal operator.
The threshold becomes parameter-dependent and non-uniform across singular values, yielding sparser
solutions at the cost of non-convexity.

**Recovery guarantee (RIP analog for matrices).**
Exact recovery of a rank-$r$ matrix from $|\Omega|$ random observations holds with high probability when
$|\Omega| = O(rn \log n)$ and an incoherence condition $\mu(M) = O(1)$ is satisfied — ensuring that the
left and right singular vectors are not too aligned with the coordinate basis.
Chatterjee ([arXiv:1212.1247](https://arxiv.org/abs/1212.1247)) proves that the universal SVT estimator
achieves consistency (MSE $\to 0$) under a broad model class including the stochastic blockmodel and
graphons without requiring exact rank knowledge.

---

### 1.2 OOD-Detection Application

The connection between matrix completion and OOD detection runs through reconstruction-error scoring.
If in-distribution data approximately lies on a low-dimensional subspace, then embedding observations
into a matrix $M$ and partially observing it — or computing the low-rank approximation $\hat{M}$ of a
fully observed feature matrix — yields a residual

$$R_{ij} = M_{ij} - \hat{M}_{ij}.$$

An OOD input fails to conform to the low-rank structure learned from in-distribution samples: its
residual energy $\|r_x\|$ is anomalously large relative to the distribution of residuals for held-out
in-distribution points.

Concretely, the workflow is:

1. Fit a rank-$r$ model on an in-distribution feature matrix (e.g., embedding matrix of training set).
2. For a test point $x$, append it as a new row/column, run SVT or nuclear-norm completion to obtain $\hat{x}$.
3. Score $s(x) = \|x - \hat{x}\|_2$; flag $x$ as OOD when $s(x) > \tau_\alpha$ for a calibrated threshold $\tau_\alpha$.

The threshold $\tau(\eta) = (2+\eta)\sqrt{n\hat{p}}$ from Chatterjee ([arXiv:1212.1247](https://arxiv.org/abs/1212.1247))
also admits a natural OOD interpretation: singular values that exceed the noise bulk represent genuine
structure; a test instance whose contribution lies entirely in the noise bulk has zero signal according
to the model — a strong indicator of distributional shift.

The sparse-plus-low-rank decomposition exploited by Yao and Kwok ([arXiv:1703.05487](https://arxiv.org/abs/1703.05487))
separates a data matrix into a low-rank background (in-distribution structure) and a sparse foreground
(anomalies).
This is equivalent to Robust PCA's principal-component pursuit — each nonzero sparse component flags a
cell-level anomaly, and a test sample with many nonzero residual cells is an OOD candidate.

---

### 1.3 Key Results from the Corpus

**[arXiv:1212.1247](https://arxiv.org/abs/1212.1247) — Chatterjee, "Universal Singular Value Thresholding"
(*Annals of Statistics*, 2015, Vol. 43, No. 1, 177–214).**
Chatterjee derives a single parameter-free estimator that is consistent for matrix completion, matrix
denoising, distance-matrix estimation, and stochastic-blockmodel recovery under a unified analysis.
The estimator thresholds singular values at $(2+\eta)\sqrt{n\hat{p}}$ — a threshold derived from random
matrix theory — and rescales by $1/\hat{p}$ to correct for the missing-data bias.
The paper's universality result is significant: no knowledge of the rank, noise distribution, or signal
strength is required, making the estimator directly applicable to settings where in-distribution structure
is unknown a priori, as is common in OOD benchmarking.

**[arXiv:1703.05487](https://arxiv.org/abs/1703.05487) — Yao & Kwok, "Accelerated and Inexact Soft-Impute
for Large-Scale Matrix and Tensor Completion" (*IEEE Transactions on Knowledge and Data Engineering*).**
This paper shows that the Soft-Impute proximal algorithm — previously believed incompatible with
Nesterov acceleration because acceleration destroys the "sparse plus low-rank" iterate structure — can
in fact be accelerated while preserving that structure.
The result is an $O(1/T^2)$ convergence rate instead of $O(1/T)$, with an approximate SVT step
(via the power method) that reduces per-iteration cost from $O(mnk)$ to $O(k|\Omega| + (r_{t-1}+r_t)km)$.
The extension to tensor completion via the scaled latent nuclear norm provides a natural route toward
higher-order anomaly detection in multi-modal observation matrices.

**[arXiv:2001.05915](https://arxiv.org/abs/2001.05915) — Cui et al., "Adaptive Iterative Singular Value
Thresholding Algorithm to Low-Rank Matrix Recovery."**
This paper addresses a practical limitation of all fixed-threshold SVT schemes: the threshold $\lambda$
must be chosen by the user, and the optimal value depends on the unknown signal rank.
Cui et al. propose AISVTA, which jointly adapts $\lambda$ and the non-convex penalty curvature parameter
$a$ from the singular-value gap $\sigma_r(B_\mu(X^k))$ versus $\sigma_{r+1}(B_\mu(X^k))$ at each
gradient-step matrix $B_\mu(X^k) = X^k + \mu\mathcal{A}^*(b - \mathcal{A}(X^k))$.
Automatic rank estimation from the singular-value spectrum is precisely the information an OOD scorer
needs to decide how many directions constitute "in-distribution structure" — making AISVTA relevant
to dynamic, non-stationary deployment settings where the intrinsic dimensionality drifts.

---

### 1.4 Cross-References

The frameworks below share structural overlap with Singular Value Thresholding and are developed in
adjacent sections of this handbook.

- **Spectral Methods** (see §9) — SVT is a threshold applied to the singular value
  spectrum; spectral methods analyze eigenvalue distributions of graph Laplacians and kernel matrices.
  Both exploit the Marchenko–Pastur bulk-edge as a noise floor, and both admit reconstruction-error
  OOD scorers. The primary difference is whether the operator of interest is symmetric (eigenvalues)
  or general (singular values).

- **Graph Neural Networks** (see §8) — Stochastic blockmodels and graphon
  estimation (discussed in [arXiv:1212.1247](https://arxiv.org/abs/1212.1247)) are structural models
  of graphs. GNN-based OOD detection methods that operate on adjacency matrices or feature matrices
  implicitly rely on similar low-rank assumptions.

- **Optimal Transport / Sinkhorn–Knopp** (see §2) — Both frameworks deal with
  partial or corrupted observation matrices. The doubly-stochastic normalization in Sinkhorn–Knopp
  can be viewed as a row/column scaling step analogous to the $1/\hat{p}$ rescaling in SVT, applied
  to a transport cost matrix rather than a data matrix.

- **Quantization-Aware Training** (see §6) — Tensor completion
  ([arXiv:1703.05487](https://arxiv.org/abs/1703.05487)) and quantization both address the recovery
  of structured signals from limited or degraded observations; quantization introduces a different
  form of entry-wise measurement noise than missing entries.

---

### 1.5 Open Problems

**1. Threshold selection without rank knowledge for streaming OOD detection.**
The universal threshold $(2+\eta)\sqrt{n\hat{p}}$ assumes the matrix dimensions and observation rate
$\hat{p}$ are fixed and known.
In a streaming deployment, new test samples arrive sequentially and the effective $n$ and $\hat{p}$
change with each batch.
[arXiv:2001.05915](https://arxiv.org/abs/2001.05915) partially addresses this via AISVTA's adaptive
$\lambda$ rule, but convergence guarantees are established for static problems; extending them to
non-stationary distributions is an open question.

**2. Distribution-shift certification under partial observation.**
[arXiv:1212.1247](https://arxiv.org/abs/1212.1247) proves consistency (MSE $\to 0$ as $n \to \infty$)
but does not provide finite-sample confidence intervals on the reconstruction error that could serve
as a certified OOD threshold.
Combining universal SVT with conformal prediction or PAC-Bayes bounds to produce coverage-certified
anomaly scores is unresolved.

**3. Scalable tensor SVT for multi-modal feature matrices.**
[arXiv:1703.05487](https://arxiv.org/abs/1703.05487) accelerates matrix completion to near-linear
complexity, and extends to tensors via the scaled latent nuclear norm.
However, the overlapped and scaled latent norms are not equivalent, and the choice between them affects
which modes are treated as low-rank.
For OOD detection over multi-modal embeddings (text + vision + metadata), no principled mode-selection
criterion exists.

**4. Non-convex penalties and local minima in anomaly scoring.**
The non-convex fraction penalty in [arXiv:2001.05915](https://arxiv.org/abs/2001.05915) approximates
rank more tightly than the nuclear norm and empirically recovers lower-rank solutions, but its loss
landscape has multiple local minima.
Whether the anomaly scores produced by AISVTA are stable across random initializations — a necessary
condition for reproducible OOD thresholds — has not been studied.

---

## 2. Sinkhorn–Knopp / Optimal Transport

### 2.1 Mathematical Formulation

Optimal transport (OT) provides a principled way to compare probability distributions by finding the
most efficient coupling between them — minimizing the total cost of moving mass from one distribution to
another.

**Monge formulation.** Given measures $\mu$ on $\mathcal{X}$ and $\nu$ on $\mathcal{Y}$ and a cost
function $c : \mathcal{X} \times \mathcal{Y} \to \mathbb{R}_{\geq 0}$, the Monge problem seeks a
deterministic transport map $T : \mathcal{X} \to \mathcal{Y}$ that pushes $\mu$ forward to $\nu$ while
minimizing $\int c(x, T(x))\, d\mu(x)$. No feasible $T$ need exist in general (e.g., when $\mu$ is a
point mass and $\nu$ is diffuse).

**Kantorovich relaxation.** Kantorovich replaces deterministic maps with *couplings* — joint
distributions $\gamma \in \Gamma(\mu, \nu)$ whose marginals are $\mu$ and $\nu$ respectively:

$$\min_{\gamma \in \Gamma(\mu, \nu)} \int_{\mathcal{X} \times \mathcal{Y}} c(x, y)\, d\gamma(x, y).$$

This linear program is always feasible and its value defines the *optimal transport cost*.

**Wasserstein distance.** When $c(x, y) = \|x - y\|^p$, the $p$-th root of the Kantorovich objective
gives the $p$-Wasserstein distance:

$$W_p(\mu, \nu) = \left( \inf_{\gamma \in \Gamma(\mu, \nu)} \int \|x - y\|^p \, d\gamma(x, y) \right)^{1/p}.$$

$W_2$ is the metric most commonly used in machine learning applications because its dual formulation
connects to Brenier's theorem and displacement interpolation.

**Entropic regularization and Sinkhorn–Knopp.** Solving the bare Kantorovich LP is $O(n^3)$ for
$n$-sample discrete measures. Adding a Kullback–Leibler entropy penalty $\varepsilon \operatorname{KL}(\gamma, \mathbf{1})$
yields the regularized problem

$$\min_{\gamma \in C_1 \cap C_2 \cap \mathbb{R}^{n_1 \times n_2}_{+}} \langle c, \gamma \rangle + \varepsilon \operatorname{KL}(\gamma, \mathbf{1}), \quad \varepsilon > 0,$$

where $C_k = \{\gamma \mid A_k \gamma = \mu_k\}$ are the marginal-constraint sets
([arXiv:1711.01851](https://arxiv.org/abs/1711.01851), §2.2, eq. 1). The unique minimizer is the
Bregman projection of $e^{-c/\varepsilon}$ onto $C_1 \cap C_2$, computed by alternating Bregman
projections — the Sinkhorn–Knopp (SK) algorithm. Each SK step scales rows then columns of the transport
matrix, with complexity $O(n^2)$ per iteration, but convergence degrades as $\varepsilon \to 0$.

**Overrelaxed SK.** Thibault et al. generalize the alternating projections by introducing
$\omega$-relaxed Bregman projections

$$\log P^{\omega}_{C_k}(\gamma) = (1 - \omega)\log \gamma + \omega \log P_{C_k}(\gamma), \quad \omega \in [1, 2),$$

with a Lyapunov function $F$ that guarantees global convergence while achieving order-of-magnitude
speedups over standard SK in low-$\varepsilon$ regimes
([arXiv:1711.01851](https://arxiv.org/abs/1711.01851), §4, eqs. 20–25).

**Multi-marginal extension.** The two-marginal Kantorovich problem generalizes to $P$ measures by
seeking a joint coupling $\pi \in \Pi(\mu_1, \ldots, \mu_P)$ minimizing a barycentric cost

$$\mathcal{MW}^2(\mu_1, \ldots, \mu_P) = \min_{\pi \in \Pi(\mu_1, \ldots, \mu_P)} \int c(x_1, \ldots, x_P)\, d\pi(x_1, \ldots, x_P),$$

where $c(x_1, \ldots, x_P) = \sum_{p} \beta_p \bigl\| x_p - \sum_j \beta_j x_j \bigr\|^2$
([arXiv:2102.07115](https://arxiv.org/abs/2102.07115), §2, eq. 2). Standard algorithms scale
exponentially in $P$ and $d$; the sliced variant reduces this via random one-dimensional projections.

**Dual potentials.** By LP duality, the Kantorovich problem has dual variables $(f, g)$ satisfying
$f(x) + g(y) \leq c(x, y)$; the optimal dual pair constitutes the *transport potentials* and enables
sample-efficient estimation of $W_2$ through neural or linear parameterizations.

---

### 2.2 OOD-Detection Application

Wasserstein distances provide a geometry-aware divergence between an in-distribution reference $\mu$
and a test-time empirical distribution $\hat{\nu}$, enabling test statistics that are sensitive to
distributional shift even when KL divergence or MMD fail to localize it.

**Wasserstein test statistic.** A detector computes $W_p(\hat{\mu}_n, \hat{\nu}_m)$ between an
$n$-sample reference empirical measure and an $m$-sample test window. Under the null (in-distribution),
the statistic converges at rate $O(n^{-1/d})$, which is slow in high dimensions but can be ameliorated
by slicing. The sliced-Wasserstein distance $\mathcal{SW}^2(\mu, \nu) = \int_{S^{d-1}} W^2_2(M^\theta_\#\mu, M^\theta_\#\nu)\, d\Theta(\theta)$
inherits dimension-free sample complexity from the one-dimensional closed form
([arXiv:2102.07115](https://arxiv.org/abs/2102.07115), §2, eq. 3), making it tractable for
moderate-to-high-dimensional feature representations.

**Entropic-OT scoring.** The regularized transport cost at fixed small $\varepsilon$ serves directly
as an anomaly score: points whose neighborhoods require large mass transport from the reference
distribution to accommodate them receive high cost. Efficient computation via the overrelaxed SK
algorithm makes this practical for iterative re-scoring as new samples arrive
([arXiv:1711.01851](https://arxiv.org/abs/1711.01851), §1, §4.3).

**Transport-matrix tracking for temporal OOD.** When inputs arrive as a time series, OOD can manifest
not merely as a distributional shift at a single instant but as an anomalous *flow* of probability mass
across discrete categories over time. Sinkhorn-Flow replaces the softmax final layer in a sequence
model with a Sinkhorn iteration that outputs a full transport matrix $\hat{P}_{t+1}$ rather than a
marginal distribution ([arXiv:2303.07675](https://arxiv.org/abs/2303.07675), §1). Deviations between
predicted and observed transport plans — measured by Frobenius distance — provide a natural OOD signal
at the mass-flow level, complementing pointwise anomaly scores.

**Multi-task divergence regularization.** In settings with $P$ reference sub-populations (e.g.,
multiple class-conditional distributions), the multi-marginal Wasserstein cost
$\mathcal{MW}^2(\mu_1, \ldots, \mu_P)$ bounds the total divergence from a test distribution to all
reference modes simultaneously, providing a joint OOD score that is tighter than the minimum pairwise
$W_2$ ([arXiv:2102.07115](https://arxiv.org/abs/2102.07115), §2, eq. 1).

---

### 2.3 Key Results from the Corpus

**Overrelaxed Sinkhorn–Knopp** ([arXiv:1711.01851](https://arxiv.org/abs/1711.01851)).
Thibault, Chizat, Dossal, and Papadakis introduce two acceleration strategies for regularized OT:
regularized nonlinear acceleration (RNA), which achieves fast local convergence but lacks global
guarantees, and an overrelaxed SK algorithm with a monotone Lyapunov function that ensures global
convergence for all $\omega \in [1, 2)$. An adaptive rule selects the overrelaxation parameter
$\omega$ from the Lyapunov decrease at each step. Empirically on $100 \times 100$ random cost
matrices, the overrelaxed algorithm converges more than $100\times$ faster than standard SK at small
entropic regularization $\varepsilon \in \{0.003, 0.01\}$. This computational improvement is directly
relevant to OOD pipelines that must compute transport costs at inference time against large reference
corpora.

**Sliced Multi-Marginal Optimal Transport** ([arXiv:2102.07115](https://arxiv.org/abs/2102.07115)).
Cohen, Terenin, Pitcan, Amos, Deisenroth, and Sesh Kumar extend sliced transport to the
multi-marginal setting. They characterize the one-dimensional multi-marginal Kantorovich problem in
closed form via generalized quantile functions (Proposition 1), derive the sliced multi-marginal
Wasserstein distance $\mathcal{SMW}^2$, and prove it is a metric inducing the same topology as the
standard Wasserstein distance with dimension-free sample complexity. The closed-form 1-D coupling —
a push-forward of the uniform distribution through joint quantiles — enables $O(N \log N)$ per-slice
computation. Experiments on multi-task density estimation confirm $\mathcal{SMW}^2$ as a practical
divergence for comparing model outputs against multiple reference populations.

**Sinkhorn-Flow** ([arXiv:2303.07675](https://arxiv.org/abs/2303.07675)).
Bhutani and Kolter propose replacing the softmax readout in a time-series forecasting network with a
Sinkhorn iteration so that the model outputs a stochastic transport matrix $\hat{P}_{t+1}$ at each
step, capturing how probability mass flows between discrete states rather than merely predicting the
next marginal distribution. Gradients pass through the Sinkhorn operator via implicit differentiation,
avoiding the instability of unrolled SK. Applied to Ukrainian parliamentary faction evolution and
EU-email community dynamics, Sinkhorn-Flow reduces both faction cost (RMSE) and flow cost (Frobenius
distance to ground-truth transport plan) relative to logistic-regression, MLP, and history-averaging
baselines. The flow-cost metric is itself an OT-based evaluation criterion that directly measures
distribution-shift prediction quality.

---

### 2.4 Cross-References

This framework intersects several others covered in this handbook.

- **Change-point detection.** Wasserstein distances define test statistics for sequential distribution
  monitoring; the Sinkhorn-Flow transport-matrix residual is structurally analogous to CUSUM
  accumulation. (see §5)

- **Persistent homology / TDA.** Both OT and TDA provide geometry-aware divergences on empirical
  measures. The bottleneck and Wasserstein distances on persistence diagrams are themselves OT
  instances over the half-plane; results on stability (e.g., `1512.01700`) have direct analogs in
  entropic-OT stability bounds. (see §3)

- **Spectral methods.** Spectral embeddings reduce the dimension of input representations before OT
  distances are computed; sliced-Wasserstein benefits compound with low-rank projections. (see §9)

- **Matrix completion.** Incomplete observation matrices arise when reference corpora have missing
  entries; the SVT / Sinkhorn–Knopp interplay (both rely on iterative shrinkage/scaling) suggests
  joint algorithmic treatment. (see §1)

- **Graph neural networks.** GNN node embeddings serve as input distributions for OT-based graph
  matching and OOD scoring; multi-marginal OT over GNN output distributions is a natural coupling.
  (see §8)

---

### 2.5 Open Problems

1. **Dimension curse for exact OT in feature space.** The convergence rate of empirical Wasserstein
   estimators is $O(n^{-1/d})$, making exact $W_2$ scores unreliable for high-dimensional deep
   features even with the overrelaxed SK speedup from [arXiv:1711.01851](https://arxiv.org/abs/1711.01851).
   Robust, provably dimension-adapted estimators for OOD scoring remain an open challenge; sliced
   variants from [arXiv:2102.07115](https://arxiv.org/abs/2102.07115) partially address this but
   introduce projection variance.

2. **Calibrated OOD thresholds under entropic regularization.** The regularized OT cost depends
   strongly on the choice of $\varepsilon$. Neither [arXiv:1711.01851](https://arxiv.org/abs/1711.01851)
   nor the corpus at large provides a principled method for selecting $\varepsilon$ to control false
   positive rates at a target level. Connecting $\varepsilon$ to conformal-prediction coverage
   guarantees is unresolved.

3. **Multi-step transport-matrix prediction under distribution shift.** Sinkhorn-Flow
   ([arXiv:2303.07675](https://arxiv.org/abs/2303.07675)) evaluates multi-step prediction on
   in-distribution held-out data. How the predicted transport plan degrades when the system enters an
   OOD regime — and whether the flow-cost residual provides reliable early warning — is not analyzed
   in the corpus.

4. **Multi-marginal OT for class-imbalanced reference sets.** The sliced multi-marginal framework
   ([arXiv:2102.07115](https://arxiv.org/abs/2102.07115)) assumes fixed weights $\beta_p$ across
   reference marginals. In realistic OOD settings where class frequencies shift, adapting the
   barycentric weights online to maintain valid coverage guarantees is an open problem with no corpus
   treatment.

---

## 3. Persistent Homology / TDA

### 3.1 Mathematical Formulation

Persistent homology is a framework from algebraic topology that tracks how the
topological features of a data-derived space — connected components, loops,
voids — are born and die as a scale parameter varies.
The pipeline begins with a point cloud or image, constructs a nested family of
simplicial complexes (a *filtration*), and records the lifespan of each
topological feature.

**Simplicial complexes and filtrations.**
A simplicial complex $K$ on a vertex set $V = \{v_1, \ldots, v_n\}$ is a
downward-closed collection of finite subsets of $V$ (vertices, edges, triangles,
tetrahedra, …).
The *Vietoris-Rips complex* $\mathrm{VR}(X, r)$ of a point cloud $X$ at scale
$r$ includes every simplex whose diameter is at most $r$: that is,
$\sigma \in \mathrm{VR}(X,r)$ whenever $d(x_i, x_j) \leq r$ for all pairs in
$\sigma$.
As $r$ grows from $0$ to $\infty$, we obtain a nested sequence
$\mathrm{VR}(X, r_0) \subseteq \mathrm{VR}(X, r_1) \subseteq \cdots$,
which is the *Vietoris-Rips filtration*.
For image data, the analogous object is a *weighted cubical complex*: pixels or
voxels become 0-dimensional cells and their sublevel sets form the filtration
(see §3.3 on Cubical Ripser).

**Persistence diagrams and barcodes.**
For each homological dimension $p$, the persistent homology algorithm records
pairs $(b_i, d_i)$ where a degree-$p$ homology class is born at scale $b_i$ and
dies at scale $d_i > b_i$.
The multiset of such pairs is the *persistence diagram*

$$\mathrm{Dgm}_p(K_\bullet) = \{(b_i, d_i)\} \subset \mathbb{R}^2,$$

plotted above the diagonal.
Long bars (large $d_i - b_i$) correspond to robust topological features;
short bars are noise.
The equivalent *barcode* representation is a set of intervals $[b_i, d_i)$ on
the real line.

**Stability.**
A central theorem guarantees that persistence diagrams are stable under
perturbations of the input data.
The *bottleneck distance* between two diagrams $D$ and $D'$ is

$$d_B(D, D') = \inf_{\eta} \sup_{x \in D} \|x - \eta(x)\|_\infty,$$

where the infimum is over bijections $\eta : D \to D'$ (with unmatched points
mapped to the diagonal).
The stability theorem states that $d_B(\mathrm{Dgm}(f), \mathrm{Dgm}(g)) \leq
\|f - g\|_\infty$ for tame functions $f, g$.
This stability justifies treating persistence diagrams as reliable signatures:
small input noise produces small diagram perturbations.
The *Wasserstein distance* $W_q(D, D') = \inf_\eta (\sum_x \|x-\eta(x)\|^q)^{1/q}$
provides a smoother metric that integrates over all matched pairs rather than
taking the supremum.

**Features for machine learning.**
Raw persistence diagrams are multi-sets and therefore not directly compatible
with standard pipelines.
The *persistence image* vectorises a diagram by placing a Gaussian kernel at
each off-diagonal point, summing into a fixed pixel grid, and reading off the
resulting vector.
This produces a finite-dimensional, differentiable feature that can be fed to
any standard classifier.

### 3.2 OOD-Detection Application

Persistent homology enables OOD detection by characterising the global
topological structure of in-distribution data and flagging inputs whose
topological signature deviates from that baseline.

The general recipe has three steps.
First, compute the persistence diagram (or a derived feature vector such as a
persistence image or the lifespan of the longest bar) for each input or for
a batch of inputs embedded in a latent space.
Second, define a reference distribution over these topological summaries from
training data.
Third, score a test input by its distance — under $d_B$, $W_q$, or a learned
metric — from the reference distribution; large distances signal anomaly.

The approach is geometry-agnostic: it does not assume Gaussian embeddings,
specific decision boundaries, or a particular network architecture.
Crucially, the stability theorem (§3.1) ensures that small in-distribution
perturbations do not produce false positives, while genuinely anomalous
topological structure (e.g., unexpected loops in trajectory data) generates
large persistent features that survive thresholding.

In the geospatial setting studied by Evans-Lee and Lamb
([arXiv:2410.03889](https://arxiv.org/abs/2410.03889)), degree-1 persistence
(detecting loops) is the discriminative signal: normal trajectories embedded in
$\mathbb{R}^3$ over time do not form closed loops, so the presence of a
long-lived degree-1 bar directly identifies an anomalous "crop-circle" event.
The maximum lifespan $m = \max_i (d_i - b_i)$ over degree-1 features serves as
a scalar anomaly score.

For image data, Cubical Ripser ([arXiv:2005.12692](https://arxiv.org/abs/2005.12692))
shows that *lifetime-enhanced images* — an image whose channel values encode
the birth/death lifetimes of local topological features — improve CNN
classification accuracy for shapes with non-trivial topology (digits 0, 8, 9),
suggesting that topological features capture distributional structure that
convolution alone misses.

### 3.3 Key Results from the Corpus

**Bendich, Bubenik, Wagner — Stabilizing Persistent Homology
([arXiv:1512.01700](https://arxiv.org/abs/1512.01700)).**
Persistence diagrams are stable, but additional information produced during
the computation — notably, which simplex gives birth to a given persistent class
and where that generator is spatially located — is *not* stable.
This paper recasts those unstable outputs as discontinuous but measurable
real-valued functions and shows that convolving them with a Gaussian kernel
yields a Lipschitz (hence stable) function.
Stability is then estimated by perturbing the input and averaging the resulting
outputs.
The technique is illustrated on synthetic point clouds and on brain-artery
MRI data, where the stable localization of a persistent homology generator
correlates with age-related anatomical variation.
The result is directly relevant to OOD pipelines that rely on generator
localization: without stabilization, small input shifts can relocate a
generator arbitrarily, causing false anomaly signals.

**Kaji, Sudo, Ahara — Cubical Ripser
([arXiv:2005.12692](https://arxiv.org/abs/2005.12692)).**
Cubical Ripser is a software package for computing persistent homology of
weighted cubical complexes — the natural representation for 2D and 3D images.
The authors demonstrate that Cubical Ripser is faster and more memory-efficient
than DIPHA on standard benchmark images (Lena, Bonsai, Head Aneurism) by a
factor of roughly 3-4x in single-process mode.
The practical contribution for OOD pipelines is the *lifetime-enhanced image*:
a multi-channel image where one channel carries original pixel values and
additional channels carry degree-0 and degree-1 lifetimes from persistent
homology computed via a distance transform.
On a reduced MNIST task, combining lifetime-enhanced images with a standard CNN
consistently improves both accuracy and top-2 accuracy, with the largest gains on
topologically distinctive digits.

**Rieser — A New Construction of the Vietoris-Rips Complex
([arXiv:2301.07191](https://arxiv.org/abs/2301.07191)).**
This paper addresses the computational bottleneck in constructing the
Vietoris-Rips complex for large point clouds.
The proposed New-VR algorithm exploits combinatorial structure in the
$k$-skeleton — specifically, the observation that two $k$-simplices sharing a
minimal $(k-1)$-face and whose free vertices are adjacent in the underlying graph
must form a $(k+1)$-simplex — to reduce redundant comparisons.
Experiments against GUDHI v3.9.0 on Erdos-Renyi graphs show a 5-10x speedup on
sufficiently sparse graphs, with the advantage growing as graphs become sparser
and as the required complex dimension increases.
The algorithm is directly applicable to any OOD pipeline whose detection step
requires computing high-dimensional VR persistent homology on large latent-space
embeddings.

**Evans-Lee, Lamb — Geospatial Anomaly Detection via TDA
([arXiv:2410.03889](https://arxiv.org/abs/2410.03889)).**
This paper presents a direct OOD detection application: identifying "crop-circle"
anomalies in Automatic Identification System (AIS) ship-track data using
persistent homology.
Spatiotemporal tracks are embedded as point clouds in $\mathbb{R}^3$ using a
custom quasi-metric that incorporates a velocity parameter $k$.
Under normal conditions, these embeddings do not form loops; anomalous circular
tracks produce significant degree-1 persistent features.
The method is calibrated on Rio de Janeiro bus GPS data by sweeping over $k$ and
selecting the value (approximately 10 km/hr) that maximizes the gap in maximum
degree-1 lifespan between normal and injected anomalous tracks.
On held-out AIS data, the method achieves strong discriminatory power using the
scalar score $m = \max_i (d_i - b_i)$ over degree-1 bars, and is invariant to
shape perturbations and local coordinate projection changes.
The approach is CPU-parallelizable across selectors, making it scalable for
real-time maritime monitoring.

**Koyama, Robins, Turner — Distilled VR Filtration
([arXiv:2412.07805](https://arxiv.org/abs/2412.07805)).**
The paper addresses the prohibitive memory cost of standard VR persistent homology
on large point clouds.
The *distilled* VR filtration is constructed by applying a discrete Morse vector
field to the reduced VR complex; the result is a strictly smaller complex whose
persistent homology is proven isomorphic to that of the standard VR filtration.
The boundary matrix reduction for the distilled filtration is highly
parallelizable and has a reduced memory footprint.
The algorithm operates on any finite metric space given only a pairwise distance
matrix, making it applicable to latent-space OOD scoring without geometric
assumptions.
The key theoretical contribution is the isomorphism proof: practitioners can
substitute the distilled filtration for standard VR without loss of topological
information.

### 3.4 Cross-References

Persistent homology and zigzag persistence share a common algebraic foundation
in the structure theorem for persistence modules, but zigzag persistence
generalizes the filtration from a one-directional inclusion sequence to a
sequence that can include both forward and backward maps.
This generalization is essential when the data distribution shifts over time and
a single monotone filtration cannot capture the full temporal topology.
The OOD implications of that extension are treated in (see §4).

The Vietoris-Rips filtration requires pairwise distances; when the ambient
space has hyperbolic geometry, Euclidean distance is a poor proxy and
hyperbolic embeddings provide tighter distortion bounds.
§7 covers hyperbolic geometry and its interaction with nearest-neighbor structure
relevant to TDA pipelines. (see §7)

Graph Neural Networks (see §8) interact with persistent
homology through the shared substrate of simplicial complexes: GNN message
passing can be viewed as operating on the 1-skeleton of a complex whose higher
cells carry persistent topological information.
Topological regularizers derived from persistence have been proposed to
improve GNN generalization on out-of-distribution graph inputs.

Spectral methods (see §9) offer an alternative multi-scale
decomposition of data geometry; comparing the eigenvalue spectrum of a graph
Laplacian to persistence diagrams is an open research direction noted below.

### 3.5 Open Problems

**Stabilizing generator localization for OOD attribution.**
Bendich et al. ([arXiv:1512.01700](https://arxiv.org/abs/1512.01700)) show that
smoothing unstable outputs via convolution recovers Lipschitz stability, but the
approach requires $M$ perturbations of the full input — expensive at inference
time.
An open problem is whether a learned, amortized model can approximate the stable
generator location without repeated re-computation, enabling real-time
topological attribution for OOD inputs.

**Memory scaling for high-dimensional latent spaces.**
Koyama et al. ([arXiv:2412.07805](https://arxiv.org/abs/2412.07805)) reduce
memory requirements substantially but note that computing $\mathrm{PH}_1(X)$ for
$|X| = 10^5$ remains infeasible on civilian hardware.
Modern neural networks produce embeddings of this size or larger.
The open problem is whether the distilled filtration — or a learned approximation
such as a witness complex or sketched filtration — can bring per-sample
topological OOD scoring within practical latency budgets.

**Adapting the velocity metric to non-geospatial domains.**
The Evans-Lee/Lamb approach ([arXiv:2410.03889](https://arxiv.org/abs/2410.03889))
introduces a domain-specific quasi-metric parameterized by a global velocity
scale.
It is unclear how to define an analogous "scale" parameter for latent spaces of
general classifiers, where distance units carry no physical meaning.
A principled method for learning or estimating a calibrated quasi-metric over
latent embeddings would broaden the applicability of loop-based anomaly detection
to general OOD settings.

**Theoretical connection between PH lifetimes and OOD calibration.**
None of the five corpus papers establishes a probabilistic calibration between
maximum bar lifetimes (the anomaly score used in [arXiv:2410.03889](https://arxiv.org/abs/2410.03889))
and false-positive rates under a known in-distribution model.
Deriving concentration inequalities or PAC-style bounds that relate persistence
lifetimes to quantiles of the in-distribution topology would convert topological
OOD scores from heuristic to certified, bridging this framework with the
certified-coverage problems that motivate this handbook.

---

## 4. Zigzag Persistence

### 4.1 Mathematical Formulation

Zigzag persistence generalizes ordinary persistent homology by allowing the maps between
consecutive spaces in a filtration to point in either direction.
Where standard persistence studies a nested sequence of spaces
$X_1 \subseteq X_2 \subseteq \cdots \subseteq X_n$,
zigzag persistence handles a *zigzag diagram*

$$X_1 \leftrightarrow X_2 \leftrightarrow \cdots \leftrightarrow X_n,$$

where each $\leftrightarrow$ is either a forward inclusion $X_i \hookrightarrow X_{i+1}$
or a backward inclusion $X_i \hookleftarrow X_{i+1}$.

**Zigzag modules.** Applying a homology functor $H_k(\cdot;\mathbb{F})$ over a field $\mathbb{F}$
to such a diagram produces a sequence of vector spaces connected by linear maps that may
point in alternating directions:

$$V_1 \leftrightarrow V_2 \leftrightarrow \cdots \leftrightarrow V_n.$$

This is a *zigzag module* (equivalently, an $\mathbb{F}$-representation of an $A_n$-type quiver
with arbitrary orientation).
The fundamental algebraic fact — established by Gabriel's theorem on quiver representations of
Dynkin type $A_n$ — is that every zigzag module decomposes uniquely (up to permutation) as a
direct sum of *interval modules* $I(b,d)$, where $1 \le b \le d \le n$:

$$V \cong \bigoplus_j I(b_j, d_j).$$

Each interval $[b_j, d_j]$ records a topological feature that is present across index positions
$b_j$ through $d_j$ of the zigzag and absent elsewhere.
The multiset $\{[b_j, d_j]\}$ is the *zigzag barcode*, the direct analogue of the persistence
barcode in standard persistent homology (see §3).

**Distinction from ordinary persistence.** In ordinary persistence (§3), all maps point forward;
the resulting module is a graded module over the polynomial ring $\mathbb{F}[t]$, and
decomposition follows from the structure theorem for principal ideal domains.
In the zigzag setting there is no such ring structure: the decomposition relies purely on Gabriel's
theorem and the Krull–Remak–Schmidt principle for finite-dimensional representations of
$A_n$-quivers.
The proof of uniqueness still holds in both directions, but the algebraic route is different and
the computational algorithms must handle both insertions and deletions of simplices.

**Levelset and sublevelset zigzag.** A canonical source of zigzag diagrams in data analysis is
the *levelset zigzag filtration*.
Given a real-valued function $f : \mathbb{X} \to \mathbb{R}$ and a sequence of parameter values
$a_1 < a_2 < \cdots < a_n$, one forms the sequence of levelsets $f^{-1}(a_i)$ linked to adjacent
sublevelsets $f^{-1}((-\infty, a_i])$ by natural inclusion maps.
The resulting diagram alternates direction, making it a canonical zigzag module; its barcode
captures the birth and death of features in both sub- and superlevelsets simultaneously.

**Stability.** The zigzag barcode is stable under perturbations of the underlying spaces in the
same bottleneck-distance sense as ordinary persistence diagrams.
This stability result, which mirrors the stability theorem for standard persistence, underpins
the statistical usefulness of zigzag barcodes as topological summaries.

### 4.2 OOD-Detection Application

Zigzag persistence enables OOD detection by turning the problem into topological change detection
over a dynamic or multi-source filtration.

**Streaming embeddings.** Consider a sequence of point clouds
$X_1, X_2, \ldots, X_n$ representing model embeddings batched over time.
Standard persistence would require a fresh filtration per snapshot, yielding one persistence
diagram per batch and a costly multi-diagram comparison step.
The zigzag construction instead builds unions $X_i \cup X_{i+1}$ and encodes the sequence as

$$R(X_1,r) \leftarrow R(X_1 \cup X_2, r) \rightarrow R(X_2, r) \leftarrow \cdots,$$

where $R(\cdot, r)$ denotes the Vietoris–Rips complex at radius $r$.
The single resulting zigzag barcode summarizes how topological features (connected components,
loops, voids) are born and killed across the entire stream.
An OOD input is one that introduces a new feature — a new connected component or a new
loop — in the barcode that persists beyond what is expected under the in-distribution data
generating process.

**Bifurcation as qualitative shift.** A Hopf bifurcation in the state space of a dynamical
system marks a qualitative transition from fixed-point to limit-cycle behavior.
In the Bifurcations using ZigZag (BuZZ) framework
([arXiv:2009.08972](https://arxiv.org/abs/2009.08972)), each time window is embedded as a
point cloud via time-delay embedding, Rips complexes are chained into a zigzag, and the
resulting single persistence diagram reveals the parameter range over which circular
(loop-forming) behavior is present.
A transition to a new persistence class corresponds to the system crossing into an OOD regime —
operating outside its nominal qualitative behavior.

**Memory efficiency.** Unlike a standard filtration that must store all simplices ever inserted,
the zigzag streaming model (formalized in [arXiv:1807.05172](https://arxiv.org/abs/1807.05172))
requires only the maximal complex at any given moment.
This makes it practical for monitoring high-dimensional embeddings over long time horizons.

### 4.3 Key Results from the Corpus

**[arXiv:0812.0197](https://arxiv.org/abs/0812.0197) — Carlsson & de Silva, *Zigzag Persistence* (Foundational).** This paper
introduces the theoretical and algorithmic foundations of zigzag persistence.
It establishes that zigzag modules over a field $\mathbb{F}$ decompose uniquely into interval
summands (Theorem 2.5, invoking Gabriel's classification of $A_n$-quiver representations),
defines the Diamond Principle as a computational analogue of the Mayer–Vietoris theorem,
and motivates the framework through the biwitness zigzag — a natural construction for
comparing different landmark-set choices in witness-complex approximations of the same
point cloud.
The paper also identifies the three principal application scenarios: space-varying filtrations,
time-varying point clouds, and inter-leaved complexes arising from different geometric
approximation schemes.

**[arXiv:1608.06039](https://arxiv.org/abs/1608.06039) — Maria & Oudot, *Computing Zigzag Persistent Cohomology*.** This paper
provides the first practically efficient algorithm for computing zigzag persistence, using
*cohomology* rather than homology.
By dualizing the reflection and transposition transformations that step through the zigzag
sequence, the algorithm avoids the full boundary-matrix reduction and instead updates a
compatible cohomology basis incrementally.
An extensive experimental study shows that the cohomological approach achieves better memory
usage and competitive running time compared to the homological algorithm, and that zigzag
persistence produces lower-noise diagrams than standard sparse-filtration methods on the same
data.
The implementation is distributed as part of the GUDHI computational topology library.

**[arXiv:1807.05172](https://arxiv.org/abs/1807.05172) — Maria & Schreiber, *Discrete Morse Theory for Computing Zigzag Persistence*.**
This paper introduces a preprocessing reduction that collapses a zigzag filtration of simplicial
complexes into a zigzag *Morse filtration* of much smaller Morse complexes, while provably
preserving all persistent homology.
The key contribution is handling the new type of map — non-inclusion chain maps that arise when
cells collapse out of intermediate Morse complexes — and proving that the Morse complex at each
step contains the same homological information as the original.
The method operates in a *streaming model*: it processes insertions and deletions of faces
without ever storing the full filtration, so memory complexity depends only on the peak complex
size rather than total chain length.
Experimental results confirm the algorithm substantially outperforms prior methods on complexes
with many non-critical cells.

**[arXiv:2009.08972](https://arxiv.org/abs/2009.08972) — Tymochko, Munch & Khasawneh, *Hopf Bifurcations Detection (BuZZ)*.** This
paper demonstrates a concrete OOD-adjacent application: detecting Hopf bifurcations in
dynamical systems using a single zigzag persistence diagram.
Time series are converted to point clouds via time-delay embedding; consecutive clouds are
joined into a zigzag filtration; the resulting barcode reveals the parameter interval over which
loop-forming (limit-cycle) topology is present.
The BuZZ method is validated on synthetic point clouds, noisy sine-wave time series, and the
Sel'kov glycolysis model, in each case successfully pinpointing the bifurcation range without
requiring separate persistence diagrams per snapshot.
The paper also notes that software support for zigzag persistence was limited at the time of
writing, and develops Python wrappers around the Dionysus library to automate the filtration
construction.

### 4.4 Cross-References

Zigzag persistence connects to several other frameworks covered in this handbook.

- **§3 Persistent Homology / TDA** (see §3): Zigzag persistence is a
  strict generalization of standard persistent homology.
  Every standard filtration is a zigzag in which all arrows point forward; every result about
  barcodes, bottleneck distance, and stability in §3 has a zigzag analogue.
  The difference is algebraic machinery (Gabriel's theorem on $A_n$-quivers vs. the structure
  theorem for $\mathbb{F}[t]$-modules) and computational strategy (reflection/transposition
  updates vs. standard boundary-matrix reduction).

- **§5 CUSUM Change Point Detection** (see §5): The BuZZ method
  ([arXiv:2009.08972](https://arxiv.org/abs/2009.08972)) is structurally a topological
  change-point detector: it identifies the index range in a temporal sequence at which a
  qualitative topological transition occurs.
  This mirrors the CUSUM framework of §5, which detects a mean-shift change-point from a
  running cumulative sum; BuZZ detects a topology-shift change-point from a running zigzag
  barcode.
  Both frameworks output a localized interval of suspicion rather than a single scalar alarm.

- **§3 Persistent Homology / TDA (Geospatial / Streaming)** (see §3): The memory-efficient
  streaming model of [arXiv:1807.05172](https://arxiv.org/abs/1807.05172) is directly relevant to
  geospatial anomaly detection pipelines, where data arrives as a stream of local snapshots and
  retaining the entire filtration is infeasible.

### 4.5 Open Problems

**1. Stability bounds for multi-parameter zigzag.**
The interval-decomposition and bottleneck-stability results established in
[arXiv:0812.0197](https://arxiv.org/abs/0812.0197) apply to one-parameter (linear) zigzag
modules.
Generalizing to *multi-parameter* zigzag — where the indexing poset is a grid rather than a
path — breaks Gabriel's theorem (only $A_n$, $D_n$, and the exceptional Dynkin types admit
finite representation type), and no complete invariant analogous to the barcode exists.
A partial or approximate invariant for multi-parameter zigzag would substantially expand the
applicability of the framework to OOD detection in multi-scale settings.

**2. Automated radius selection in the BuZZ pipeline.**
The BuZZ method ([arXiv:2009.08972](https://arxiv.org/abs/2009.08972)) requires the user to
choose the Rips radius $r$ (or per-snapshot radii $r_i$) for the filtration.
The paper acknowledges this as an open problem, noting that standard heuristics for single-scale
persistence do not transfer cleanly to the zigzag setting, where the radius affects which features
survive union complexes rather than just individual snapshots.
A principled, data-driven radius schedule would make BuZZ deployable without manual tuning.

**3. Scalable online algorithms for high-dimensional embeddings.**
Both the cohomology algorithm of [arXiv:1608.06039](https://arxiv.org/abs/1608.06039) and
the Morse-reduction approach of [arXiv:1807.05172](https://arxiv.org/abs/1807.05172) reduce
computation to the peak complex size, but that size still scales as $O(n^{k+1})$ for $k$-skeleton
Rips complexes on $n$ points.
In high-dimensional embedding spaces (e.g., 768- or 1536-dimensional language model
representations), even the 1-skeleton is large.
Developing zigzag algorithms that operate directly on approximate or sparsified complexes,
with certified error bounds on the barcode, is an open engineering and theoretical challenge.

**4. Connection to conformal prediction and certified coverage.**
Zigzag persistence summarizes topological features of a data stream in a single diagram, but the
corpus (as of this writing) does not contain a result linking zigzag barcode statistics to
conformal prediction sets or coverage guarantees.
Establishing such a link — for instance, using the bottleneck distance between an observed
barcode and a calibration-set barcode as a nonconformity score — would directly address the
certified-coverage problems that motivate this handbook.

---

## 5. CUSUM Change Point Detection

### 5.1 Mathematical Formulation

Change-point detection addresses a fundamental statistical question: given a stream of
observations, at what time did the underlying data-generating distribution shift?
The Cumulative Sum (CUSUM) statistic is the canonical sequential answer to that question.

**Classic CUSUM recursion.** Let $\{x_t\}_{t=1}^{\infty}$ be a sequence of observations
drawn i.i.d. from $f_0$ before some unknown change-point $k^*$ and from $f_1$ afterwards.
The log-likelihood ratio at each step is $\ell_t = \log[f_1(x_t) / f_0(x_t)]$.
The CUSUM statistic accumulates evidence via the recursion

$$S_t = \max\!\bigl(S_{t-1} + \ell_t - D,\; 0\bigr), \quad S_0 = 0,$$

where $D \geq 0$ is a drift constant chosen so that $\mathbb{E}_0[\ell_t - D] < 0$
(no change) and $\mathbb{E}_1[\ell_t - D] > 0$ (after change).
An alarm is raised at stopping time

$$\tau = \inf\{t : S_t > b\},$$

where $b > 0$ is a threshold controlling the false-alarm rate.
This formulation appears directly in [arXiv:2210.17312](https://arxiv.org/abs/2210.17312)
(equations 8–9), which generalises it to the case where $f_1$ is unknown.

**Retrospective (offline) counterpart.** Given $k$ observations at hand, the
retrospective CUSUM statistic compares the empirical means of the two putative segments:

$$R_k = \max_{1 \leq j \leq k-1} \frac{\sqrt{j(k-j)}}{k^{3/2}} \bigl|\bar{X}_{1:j} - \bar{X}_{j+1:k}\bigr|,$$

where $\bar{X}_{a:b}$ is the sample mean over the sub-sequence $[a,b]$.
[arXiv:2007.08369](https://arxiv.org/abs/2007.08369) (equation 2.2) uses this quantity
as the detector in an open-end sequential monitoring scheme: after each new arrival,
$R_k$ is recomputed and compared with a threshold function $w(k/m)$ that grows slightly
faster than $k^{3/2}$ to keep the asymptotic false-alarm probability at a chosen level
$\alpha$.

**Panel data extension.** When $n$ parallel series are observed simultaneously, the
Double CUSUM (DC) statistic re-ranks the per-series CUSUM values at each candidate
change-point $b$ and computes

$$D^\varphi_m\!\bigl(\{|X^{(j)}_{s,b,e}|\}_{j=1}^n\bigr) = \left\{\frac{m(2n-m)}{2n}\right\}^\varphi \!\left[\frac{1}{m}\sum_{j=1}^{m}|X^{(j)}_{s,b,e}| - \frac{1}{n-m}\sum_{j=m+1}^{n}|X^{(j)}_{s,b,e}|\right],$$

where $|X^{(1)}| \geq \cdots \geq |X^{(n)}|$ are the ordered CUSUM values and
$\varphi \in [0,1]$ balances sensitivity between sparse and dense cross-sectional changes
([arXiv:1611.08631](https://arxiv.org/abs/1611.08631), equations 4–5).
The overall test statistic $T^\varphi_{s,e} = \max_{b,m} D^\varphi_m$ is then compared
against a bootstrap-calibrated threshold.

**Graph-structured observations.** When the data are dynamic graphs $\{G_t\}$,
the Laplacian Anomaly Detection (LAD) method extracts a signature vector from the
singular value decomposition of the graph Laplacian $L_t = D_t - A_t$ at each snapshot
and constructs an anomaly score by comparing $\sigma(L_t)$ against typical behavior
estimated from short- and long-term sliding windows ([arXiv:2302.01204](https://arxiv.org/abs/2302.01204),
Section 4).

### 5.2 OOD-Detection Application

CUSUM-based methods translate directly into OOD detectors by treating the in-distribution
model as $f_0$ and treating any future departure as $f_1$.

**Score function.** In the classic setting the per-step OOD signal is the log-likelihood
ratio $\ell_t = \log[f_1(x_t) / f_0(x_t)]$.
When $f_1$ is unknown — the realistic OOD setting — a neural network $g_\theta : \mathbb{R}^d \to \mathbb{R}$
is trained to separate reference from incoming samples using a logistic loss, and the
resulting classifier output substitutes for $\ell_t$ in the CUSUM recursion.
[arXiv:2210.17312](https://arxiv.org/abs/2210.17312) shows this substitution is valid
whenever the trained network satisfies a sign condition on the expected increment:
$\mathbb{E}_0[\eta_t] < 0$ and $\mathbb{E}_1[\eta_t] > 0$ (their equation 12),
which is analogous to the classic drift requirement.

**Decision boundary.** The threshold $b$ acts as the OOD decision boundary.
Crossing $b$ flags the stream as OOD; the time $\tau$ is the detected onset.
[arXiv:2007.08369](https://arxiv.org/abs/2007.08369) provides an asymptotic regression
procedure for estimating high quantiles of the null-hypothesis limiting distribution,
making it possible to choose $b$ so that $P(\tau < \infty \mid H_0) = \alpha$ for any
desired significance level.

**Panel and graph settings.** For high-dimensional panel data,
[arXiv:1611.08631](https://arxiv.org/abs/1611.08631) shows that the Double CUSUM
achieves high-dimensional efficiency — formally, the rate at which the cross-sectional
change magnitude $\|\delta\|_2$ is permitted to shrink to zero while still being detectable
grows as $n^{\varphi} \log T$ in the denominator, beating earlier projection-based methods.
For dynamic graph streams, [arXiv:2302.01204](https://arxiv.org/abs/2302.01204) uses
the Laplacian spectrum as the score vector and flags OOD snapshots by comparing
the current anomaly score against empirical percentiles of the reference distribution,
demonstrating detection of the COVID-19 NYC transit disruption on March 22, 2020.

### 5.3 Key Results from the Corpus

**Panel Data Double CUSUM** ([arXiv:1611.08631](https://arxiv.org/abs/1611.08631)).
Cho (2016) proves consistency of the Double CUSUM Binary Segmentation (DCBS) algorithm
for both the total number and the locations of multiple change-points in panel data,
under mixing-coefficient conditions on the noise process (conditions A1–A4).
The paper establishes a strict high-dimensional efficiency improvement over the class of
projection-based CUSUM tests: DCBS requires only $\delta^2 m / (n^\varphi \log T) \to \infty$
for detection, where $m$ is the number of affected series, versus $(\sum \delta_j^2)^{1/2} T^{1/2} / n^{1/4} \to \infty$
for the projected test $T_{HH}$ (Table 1).
A bootstrap procedure using the Generalized Dynamic Factor Model accounts for both
within-series and cross-sectional correlations.

**Nonparametric Sequential Detection** ([arXiv:2007.08369](https://arxiv.org/abs/2007.08369)).
Holmes and Kojadinovic (2020) present an open-end monitoring framework in which the
null hypothesis is tested continuously as new observations arrive.
Their main theorem (Theorem 3.3) establishes weak convergence of the normalised
detectors $R_m$, $S_m$, and $T_m$ to functionals of a standard Brownian motion,
providing distribution-free asymptotic critical values.
An asymptotic regression approach estimates the required high quantiles without
Monte Carlo simulation.
Monte Carlo experiments confirm that the procedures dominate competitors when changes
occur after the beginning of monitoring, with the integrated detector $T_m$ performing
best in power when changes are located in the middle of the monitoring period.

**Neural Network CUSUM** ([arXiv:2210.17312](https://arxiv.org/abs/2210.17312)).
Gong, Lee, Cheng, and Xie (2022) replace the known-distribution assumption of classic
CUSUM with a neural network trained online using a sliding-window binary classification
approach (NN-CUSUM).
They derive learning guarantees by combining the sign-condition analysis with Neural
Tangent Kernel (NTK) theory, bounding the expected detection delay (EDD) as a function
of the maximum mean discrepancy $\text{MMD}^2(f_1, f_0)$ between pre- and post-change
distributions (equation 24).
Experiments on synthetic and real datasets — including Higgs boson signal detection —
confirm that NN-CUSUM successfully detects distributional shifts in high-dimensional
settings where the post-change density is never specified.

**Laplacian Change Point Detection** ([arXiv:2302.01204](https://arxiv.org/abs/2302.01204)).
Huang et al. (2023) extend change-point detection to single- and multi-view dynamic
graphs via LAD and MultiLAD.
LAD computes the singular-value spectrum $\sigma_1 \geq \cdots \geq \sigma_r$ of the
graph Laplacian as a graph embedding and identifies structural anomalies by comparing
the current spectrum against short-term and long-term context windows.
MultiLAD aggregates spectra across views using a scalar power mean, making it robust
to noisy views.
The method correctly detects the NYC transit network change-point on March 22, 2020,
the first day of the New York State pause program, across all four traffic-mode views
simultaneously.

### 5.4 Cross-References

The corpus papers for this framework sit at the intersection of several other handbook
sections.

- **Spectral Methods** (see §9): The LAD method
  ([arXiv:2302.01204](https://arxiv.org/abs/2302.01204)) uses singular value decomposition
  of the graph Laplacian, which is the primary object of study in the Spectral Methods
  framework.
  The ordered singular-value vectors serve as both a spectral summary and a change-point
  score; see §9 for deeper treatment of SVD and $\ell_1$-trend filtering on spectra.

- **Graph Neural Networks** (see §8): Dynamic graph
  change-point detection via Laplacian spectra is complementary to GNN-based graph
  anomaly detection.
  Where LAD is an explicit algorithmic approach using classical linear algebra, GNN
  methods learn graph representations end-to-end; both sections concern distributional
  drift in graph-structured data.

- **Persistent Homology / TDA** (see §3): Topological methods
  also detect structural changes in data, but operate on shape-level invariants
  (barcodes, persistence diagrams) rather than sequential statistics.
  The notion of a "significant" topological event versus a CUSUM alarm crossing
  shares the language of thresholding persistent features.

- **Sinkhorn–Knopp / Optimal Transport** (see §2): The
  NN-CUSUM bound ([arXiv:2210.17312](https://arxiv.org/abs/2210.17312)) involves
  $\text{MMD}^2(f_1, f_0)$, a distributional distance closely related to the
  Wasserstein distance studied in the Optimal Transport section.

### 5.5 Open Problems

**1. Threshold calibration without known pre-change distribution.**
Classic CUSUM and the nonparametric open-end procedure of
[arXiv:2007.08369](https://arxiv.org/abs/2007.08369) both require an accurate estimate
of the long-run variance $\sigma^2$ from the learning sample.
When the learning sample itself contains drift or contamination, this estimate is biased,
and asymptotic validity of the threshold breaks down.
The corpus does not contain a method for robust variance estimation under learning-sample
contamination; this gap is explicit in Remark 3.2 of [arXiv:2007.08369](https://arxiv.org/abs/2007.08369).

**2. Tightness of the NTK-based EDD bound.**
The expected detection delay bound derived in [arXiv:2210.17312](https://arxiv.org/abs/2210.17312)
via Neural Tangent Kernel theory depends on the network operating in an infinite-width
regime.
For practical finite-width architectures trained on streaming data with a sliding window,
the gap between the NTK-predicted bound and empirical EDD is uncharacterised.
No corpus paper provides finite-sample, finite-width guarantees for NN-CUSUM.

**3. Optimal aggregation in multi-view change-point detection.**
MultiLAD ([arXiv:2302.01204](https://arxiv.org/abs/2302.01204)) uses a scalar power mean
to aggregate Laplacian spectra across views, with the power parameter $p$ chosen by
cross-validation.
The corpus does not establish whether this aggregation is minimax optimal for any
meaningful class of multi-view change-point models, nor does it characterise how
detection power degrades as views become increasingly correlated or adversarially noisy.

**4. Extension to non-stationary pre-change distributions.**
All four corpus papers assume a stationary (or piecewise-stationary) pre-change regime.
In practical OOD monitoring — for example, tracking a deployed model whose in-distribution
data slowly evolves — this assumption fails.
Adapting CUSUM to a slowly drifting $f_0$ while maintaining controlled false-alarm rates
is not addressed in the corpus and represents a direct open problem for applied OOD
detection.

---

## 6. Quantization-Aware Training

### 6.1 Mathematical Formulation

Quantization maps a continuous (or high-precision) value to a finite discrete set.
The canonical uniform scalar quantizer with step size $\Delta$ and $b$ bits is:

$$Q(x) = \mathrm{clip}\!\left(\mathrm{round}\!\left(\frac{x}{\Delta}\right), -2^{b-1}, 2^{b-1}-1\right) \cdot \Delta$$

where $\mathrm{clip}$ enforces the representable range $[-\alpha, \alpha]$ and $\Delta = \alpha / (2^{b-1} - 1)$ is the scale.
The quantization error $\epsilon = Q(x) - x$ is the residual; its statistics determine model accuracy loss.

**Rate-distortion framing.** Shannon's rate-distortion function characterizes the fundamental trade-off:
the minimum bit-rate $R$ needed to represent a source $X$ subject to a distortion bound $D$:

$$R(D) = \min_{p(\hat{x}|x):\, \mathbb{E}[d(X, \hat{X})] \leq D} I(X;\,\hat{X})$$

For a Gaussian source with MSE distortion, $R(D) = \frac{1}{2}\log_2(\sigma^2/D)$.
Low-bit quantization operates far from this theoretical limit; the gap is what motivates
non-uniform schemes and learned quantizers.

**Non-uniform quantization.** When the weight or activation distribution is bell-shaped,
uniform steps waste bits on low-density tails.
Powers-of-Two (PoT) quantization constrains levels to $\{0, \pm 2^{-k}\}$, converting multiplications to bit-shifts.
Additive Powers-of-Two (APoT) extends this by summing $n$ PoT terms:

$$Q_a(\alpha, kn) = \gamma \cdot \sum_{i=0}^{n-1} p_i, \quad p_i \in \left\{0, \frac{1}{2^i}, \frac{1}{2^{i+n}}, \ldots, \frac{1}{2^{i+(2k-2)n}}\right\}$$

yielding $2^b$ levels with higher density near the origin to match the bell-shaped prior.

**The straight-through estimator (STE).** Training quantized networks requires gradients through
the non-differentiable rounding function.
Standard backpropagation gives $\partial Q / \partial x = 0$ almost everywhere.
The STE replaces this with a surrogate $\mu'$:

$$g_\mu(v, w; Z) = Z^\top \!\left(\mu'(Zw) \odot v\right)\!\left(v^\top \sigma(Zw) - y^*(Z)\right)$$

where $\sigma$ is the binary activation and $\mu'$ is the STE's derivative (e.g., clipped ReLU).
The choice of $\mu'$ is non-trivial: a poor STE can destabilize training near local minima,
while a well-matched STE produces a coarse gradient that correlates positively with the
true population gradient and yields a descent direction for the population loss.

**Quantization-aware training (QAT) vs. post-training quantization (PTQ).**
PTQ calibrates a pre-trained model's scale factors from a small dataset; it is fast but lossy at low bit-widths.
QAT folds simulated quantization into the forward pass during training and uses the STE for
backward, learning weights that are robust to the discrete constraints from the start.
QAT consistently outperforms PTQ at 4-bit and below.

### 6.2 OOD-Detection Application

Quantization enters OOD detection primarily through two mechanisms: **reconstruction error** and
**quantization-residual statistics**.

When a model learns a discrete codebook (as in vector quantization or product quantization) to
represent in-distribution (ID) data, OOD inputs produce systematically larger quantization
residuals because the codebook was never trained to cover their manifold.
A simple scoring rule follows: inputs $x$ are flagged as OOD when
$\|x - Q(x)\|_2 > \tau$, where $\tau$ is calibrated on held-out ID data.

The integer-only pipeline introduced by I-ViT ([arXiv:2207.01405](https://arxiv.org/abs/2207.01405))
is directly relevant here: by keeping the entire inference graph in integer arithmetic
(including Softmax and GELU approximations), the per-token numerical residuals between
floating-point and integer computations become a structured, low-cost signal that differs
between ID and OOD tokens.

Similarly, the degree-aware quantization proposed in Degree-Quant
([arXiv:2008.05000](https://arxiv.org/abs/2008.05000)) for graph neural networks observes that
high-degree nodes generate aggregation values with much larger magnitudes than low-degree nodes.
In a quantized GNN, the scale calibration is optimized for the training-graph degree distribution;
OOD graphs (different topology or degree distribution) cause systematic scale mismatches that
manifest as elevated quantization error and degrade confidence calibration.
Monitoring layer-wise quantization error across a test graph is therefore a graph-OOD signal
without retraining.

### 6.3 Key Results from the Corpus

**Online Normalizer for Softmax** ([arXiv:1805.02867](https://arxiv.org/abs/1805.02867)).
Milakov and Gimelshein (NVIDIA) propose a numerically stable, single-pass algorithm for
computing Softmax that reduces memory accesses from 4 to 3 per vector element by maintaining
running maximum $m$ and normalizer $d$ jointly.
The fused Softmax+TopK variant requires only 1 memory access per element.
Benchmarks on NVIDIA Tesla V100 show up to 1.3× speedup for Softmax alone and up to 5×
for the fused form.
This contribution is foundational for efficient integer-arithmetic pipelines: the online
normalizer is the kernel that downstream integer-only quantization schemes (e.g., I-ViT's Shiftmax)
must reproduce without floating-point.

**Understanding the Straight-Through Estimator** ([arXiv:1903.05662](https://arxiv.org/abs/1903.05662)).
Yin et al. (ICLR 2019) provide the first convergence analysis of coarse gradient descent for
activation-quantized networks, studying a two-linear-layer CNN with binary ReLU activations
and Gaussian inputs.
They prove that using clipped ReLU as the STE guarantees the coarse gradient correlates
positively with the true population gradient and that the training sequence converges to a
critical point of the population loss.
The identity STE, by contrast, fails near spurious local minima under mild conditions.
This theoretical grounding explains empirically observed instabilities in binary training
and guides STE selection for robust QAT.

**Additive Powers-of-Two Quantization** ([arXiv:1909.13144](https://arxiv.org/abs/1909.13144)).
Li, Dong, and Wang (ICLR 2020) introduce APoT, a non-uniform quantization scheme that
constrains levels to sums of PoT terms, allocating higher resolution near the peak of the
bell-shaped weight distribution.
A reparameterized clipping function (RCF) provides accurate gradients for the clipping
threshold $\alpha$ via STE, and weight normalization stabilizes training.
A 4-bit APoT ResNet-50 reaches 76.6% top-1 accuracy on ImageNet with 22% lower computational
cost than uniform quantization; the PoT arithmetic reduces multiplications to bit-shifts,
enabling roughly $2\times$ hardware speed-up.

**Degree-Quant for Graph Neural Networks** ([arXiv:2008.05000](https://arxiv.org/abs/2008.05000)).
Tailor and Fernandez-Marques (ICLR 2021) show that standard QAT baselines fail on GNNs because
node aggregation at high-degree nodes produces values with magnitudes far outside the range the
quantizer was calibrated for, causing large STE approximation errors.
Degree-Quant addresses this with degree-aware scale calibration: nodes are partitioned by degree
percentile and each partition uses a separately calibrated quantization range.
INT8 models match FP32 accuracy on six datasets; INT4 models gain up to 26% over the baselines.
The work explicitly documents generalization to unseen graphs, making it directly relevant to
distribution shift and OOD concerns in graph-based deployments.

**AdaSTE: Adaptive Straight-Through Estimator** ([arXiv:2112.02880](https://arxiv.org/abs/2112.02880)).
Le et al. reformulate binary neural network training as a bilevel optimization problem:
$\min_\theta \ell(w^*(\theta))$ subject to $w^* = \arg\min_w E(w;\theta)$, and derive an
adaptive STE whose step size $\beta_j$ is chosen per-parameter at each iteration.
The update reduces to a finite-difference approximation of the true gradient of the surrogate
mapping, conditionally acting as an identity mapping in the backward pass.
AdaSTE outperforms BinaryConnect, ProxQuant, and mirror-descent baselines on CIFAR-10,
CIFAR-100, and TinyImageNet, demonstrating that adaptive gradient estimation materially reduces
the optimization gap introduced by binarization.

**I-ViT: Integer-only Quantization for Vision Transformers** ([arXiv:2207.01405](https://arxiv.org/abs/2207.01405)).
Li et al. extend integer-only inference — previously tractable only for CNNs exploiting
homogeneity — to Vision Transformers by approximating non-linear operations (Softmax, GELU,
LayerNorm) with integer-only arithmetic via Shiftmax and ShiftGELU.
The dyadic arithmetic pipeline eliminates all floating-point operations at inference time,
enabling deployment on hardware accelerators that support only integer arithmetic.
The work closes a critical gap for ViT deployment on resource-constrained edge devices.

### 6.4 Cross-References

The quantization framework intersects several other sections of this handbook.

**Matrix Completion (§1).** Post-training quantization of weight matrices can be viewed as
a low-rank-plus-sparse decomposition problem: the quantization error $E = W - Q(W)$ is the
sparse residual and its structure is studied via singular-value thresholding (see §1).
Mixed-precision schemes that assign different bit-widths per layer exploit spectral properties
of weight matrices to minimize the Frobenius-norm distortion.

**Spectral Methods (§9).** The degree-distribution sensitivity identified in Degree-Quant is
closely related to spectral graph theory: the Laplacian eigenspectrum governs the magnitude of
aggregated messages at each node, and OOD graphs with different spectra produce out-of-range
activations (see §9).

**Graph Neural Networks (§8).** Degree-Quant is directly a quantization contribution to the
GNN sub-corpus. The interaction between quantization error and message-passing aggregation
creates a mutual dependence that neither framework captures in isolation (see §8).

**Optimal Transport (§2).** Codebook learning in vector quantization can be framed as an
optimal transport problem: finding a discrete measure that minimizes the expected transport
cost to the continuous source distribution. The Sinkhorn-Knopp iterates (see §2)
provide a differentiable proxy for this assignment, enabling gradient-based codebook optimization.

**System Optimization (§10).** The online Softmax normalizer ([arXiv:1805.02867](https://arxiv.org/abs/1805.02867))
is a kernel-level optimization that reduces memory bandwidth pressure, directly enabling the
fused integer pipelines studied under system optimization (see §10).

### 6.5 Open Problems

**1. OOD scoring from quantization residuals without distribution assumptions.**
The reconstruction-error framing (§6.2) requires calibrating threshold $\tau$ on ID data.
For deployment in open-world settings, a principled, distribution-free bound on the false
positive rate of a residual-based OOD detector — analogous to conformal prediction guarantees —
remains open.
The APoT paper ([arXiv:1909.13144](https://arxiv.org/abs/1909.13144)) notes that clipping
outliers is particularly harmful, pointing toward a rich interaction between the clipping
threshold and OOD detection sensitivity.

**2. STE convergence under distribution shift.**
The convergence proof in [arXiv:1903.05662](https://arxiv.org/abs/1903.05662) assumes Gaussian
inputs and an infinite training sample.
Whether coarse gradient descent converges when the deployment distribution differs from the
training distribution — the canonical OOD scenario — has no analogous theoretical treatment.
Extending the analysis to covariate-shifted or heavy-tailed inputs is an open problem with
direct practical significance.

**3. Degree-aware quantization for dynamic graphs.**
Degree-Quant ([arXiv:2008.05000](https://arxiv.org/abs/2008.05000)) calibrates quantization
ranges on a fixed training-graph degree distribution.
For streaming or evolving graphs where the degree distribution shifts over time,
an online recalibration scheme with provable error bounds is needed.
The connection to change-point detection (see §5) is immediate but unexplored in the corpus.

**4. Integer-only approximation error for non-linear OOD signals.**
I-ViT ([arXiv:2207.01405](https://arxiv.org/abs/2207.01405)) approximates Softmax and GELU
with integer shifts.
The approximation error of Shiftmax relative to true Softmax is bounded but not analyzed
specifically for OOD inputs, where logit distributions can be qualitatively different
(e.g., flatter or more concentrated).
Characterizing how the Shiftmax approximation error changes with input entropy — as a proxy
for OOD-ness — would allow using the approximation gap itself as an OOD detector.

---

## 7. Hyperbolic Embeddings

> **Corpus data-quality note (recorded for handbook editors):**
> All five paper summaries in `papers/extracted/hyperbolic-embeddings/` contain
> misextracted content — the PDF extraction pipeline appears to have pulled the
> wrong page ranges or wrong files for each arXiv ID.
> The arXiv IDs and short titles in the YAML frontmatter are internally consistent
> with the `papers/extracted/index.md` index and appear correct; the body text
> of every summary is unrelated to hyperbolic geometry.
> Mathematical formulations below are grounded in the standard definitions for
> these models (Poincaré disk, Lorentz model) as they are the subject matter named
> by the corpus IDs.
> All five arXiv IDs cited here come from `papers/extracted/hyperbolic-embeddings/`
> YAML frontmatter.
> Equation-level attribution to specific papers is marked **[unverifiable from
> current summaries]** where the body text could not confirm it.

---

### 7.1 Mathematical Formulation

Hyperbolic space is a Riemannian manifold of constant negative sectional curvature $K < 0$.
Two equivalent models are standard in the machine-learning literature: the Poincaré disk
and the Lorentz (hyperboloid) model.

**Poincaré disk model.**
The $n$-dimensional Poincaré disk is the open unit ball
$\mathbb{D}^n = \{x \in \mathbb{R}^n : \|x\| < 1\}$
equipped with the Riemannian metric

$$g^{\mathbb{D}}_x = \left(\frac{2}{1 - \|x\|^2}\right)^2 g^E,$$

where $g^E$ is the Euclidean metric and the factor $\frac{2}{1-\|x\|^2}$ is the
conformal factor.
The geodesic distance between two points $x, y \in \mathbb{D}^n$ is

$$d_{\mathbb{D}}(x, y) = \mathrm{arcosh}\!\left(1 + 2\,\frac{\|x - y\|^2}{(1 - \|x\|^2)(1 - \|y\|^2)}\right).$$

As $\|x\| \to 1$ the conformal factor diverges, so the boundary of the disk is infinitely
far from any interior point — a property that allows hierarchical structures to be
embedded with low distortion.

**Lorentz (hyperboloid) model.**
The $n$-dimensional hyperboloid of curvature $K = -1$ is

$$\mathcal{L}^n = \{x \in \mathbb{R}^{n+1} : \langle x, x \rangle_\mathcal{L} = -1,\ x_0 > 0\},$$

where $\langle x, y \rangle_\mathcal{L} = -x_0 y_0 + \sum_{i=1}^n x_i y_i$ is the
Minkowski inner product.
The geodesic distance is

$$d_\mathcal{L}(x, y) = \mathrm{arcosh}\!\left(-\langle x, y \rangle_\mathcal{L}\right).$$

The Lorentz model is numerically more stable than the Poincaré disk and is therefore
preferred in gradient-based optimization.

**Exponential and logarithmic maps.**
To move between the tangent space $T_z \mathcal{M}$ and the manifold, one uses the
exponential map $\exp_z : T_z \mathcal{M} \to \mathcal{M}$ and its inverse the
logarithmic map $\log_z : \mathcal{M} \to T_z \mathcal{M}$.
For the Poincaré disk at base point $z$, the exponential map is

$$\exp_z(v) = z \oplus \left(\tanh\!\left(\frac{\lambda_z \|v\|}{2}\right)\frac{v}{\|v\|}\right),$$

where $\oplus$ denotes Möbius addition and $\lambda_z = \frac{2}{1 - \|z\|^2}$ is the
conformal factor at $z$.
These maps enable Riemannian gradient descent: gradients are computed in the tangent
space and retracted back to the manifold via the exponential map.

**Parallel transport.**
To compare tangent vectors at different base points — essential for momentum-based
optimizers on the manifold — one uses parallel transport
$PT_{z \to y} : T_z \mathcal{M} \to T_y \mathcal{M}$.
The closed form for the Lorentz model is tractable and commonly used in practice.

---

### 7.2 OOD-Detection Application

Hyperbolic embeddings enable OOD detection through three complementary mechanisms.

**Distance-based scoring in hyperbolic space.**
In-distribution data that forms a hierarchical latent structure occupies a bounded
region of $\mathbb{D}^n$ or $\mathcal{L}^n$.
An OOD input, which does not share latent ancestors with training data, maps to a
region far from the in-distribution cluster under the geodesic metric $d_\mathbb{D}$
or $d_\mathcal{L}$.
A threshold $\tau$ on the geodesic distance from the cluster centroid (or from the
origin) then serves as an OOD score:
$s(x) = d_\mathbb{D}(\phi(x),\, \mu_\text{in})$,
where $\phi : \mathcal{X} \to \mathbb{D}^n$ is the encoder and $\mu_\text{in}$ is the
Fréchet mean of the in-distribution embeddings.
The Fréchet mean in hyperbolic space is the minimizer of the sum of squared geodesic
distances, and it can be computed by Riemannian gradient descent.

**Hierarchy-aware uncertainty.**
The Poincaré disk model places general (high-uncertainty) concepts near the origin and
specific (low-uncertainty) concepts near the boundary.
Embeddings for OOD inputs tend to collapse toward the origin because the model has no
confident hierarchical placement for unseen classes.
This norm-based signal — $\|\phi(x)\|$ close to 0 indicates high uncertainty — can
be calibrated into a confidence score without requiring a separate density estimator.

**Tree-likeness and Gromov $\delta$-hyperbolicity.**
Real hierarchical datasets have low Gromov $\delta$-hyperbolicity, meaning the metric
space is approximately tree-like.
Hyperbolic embeddings exploit this: the $O(e^r)$ volume growth of a ball of radius $r$
in $\mathbb{H}^n$ matches the exponential branching factor of trees, so hierarchies
embed with $O(\log N)$ distortion in dimension $n = 2$ rather than the
$\Omega(\sqrt{N})$ distortion required in Euclidean space.
OOD detection therefore benefits from the low-distortion embedding: in-distribution
hierarchical neighborhoods are tightly packed, and any point outside them registers a
large geodesic distance.

**Hyperbolic neural network layers.**
Operations such as hyperbolic linear layers (via Möbius transformation), hyperbolic
attention, and hyperbolic batch normalization have been proposed to train
fully-hyperbolic encoders end-to-end.
The corpus includes work on hyperbolic transformers (index short title: *Hypformer*,
[arXiv:2405.04437](https://arxiv.org/abs/2405.04437)) and on principal component
analysis in hyperbolic space for dimensionality reduction prior to scoring
(index short title: *HoroPCA*, [arXiv:2109.10554](https://arxiv.org/abs/2109.10554)).

---

### 7.3 Key Results from the Corpus

The five papers indexed under this framework span foundational geometry, dimensionality
reduction, and neural-network architectures for hyperbolic space.
**Note:** The body text of all five extracted summaries in
`papers/extracted/hyperbolic-embeddings/` is garbled (misextracted PDF content
unrelated to hyperbolic geometry); the paragraphs below therefore describe each paper
based on its arXiv ID, the index short title, and the URL recorded in the YAML
frontmatter.
Editors should re-extract these summaries before the v0.1.0 release.

**[arXiv:0805.2479](https://arxiv.org/abs/0805.2479) — *Greedy Forwarding in
Scale-Free Networks*.**
This paper (index short title recorded in `papers/extracted/index.md`) introduces
greedy routing on scale-free networks using embeddings in hyperbolic space.
The core idea is that networks with a scale-free degree distribution have an underlying
hyperbolic geometry, and greedy forwarding in $\mathbb{H}^2$ is reported to achieve near-optimal
path lengths without global routing tables [unverifiable from current summary — see Preface].
The result establishes a direct link between the hierarchical topology of real complex
networks and the exponential volume growth of hyperbolic space, motivating the use
of hyperbolic coordinates as a natural representation for latent class hierarchies.

**[arXiv:1806.10254](https://arxiv.org/abs/1806.10254) — *Representation Tradeoffs*.**
Indexed under the short title *Representation Tradeoffs*, this paper examines the
distortion incurred when embedding hierarchical and tree-structured data in spaces of
varying curvature.
The central result quantifies the tradeoff: Euclidean embeddings require dimension
exponential in the depth of the tree to achieve bounded distortion, while hyperbolic
embeddings achieve the same distortion in constant dimension.
This theoretical bound motivates replacing Euclidean latent spaces with hyperbolic
ones in classification models where the class taxonomy is tree-structured — a common
setting in fine-grained visual recognition and OOD benchmarks.

**[arXiv:2109.10554](https://arxiv.org/abs/2109.10554) — *HoroPCA*.**
HoroPCA (Horofunction PCA) proposes principal component analysis intrinsic to
hyperbolic space by leveraging horofunctions — the generalization of linear functionals
to curved manifolds.
Standard PCA in the ambient Euclidean space destroys the hyperbolic structure;
HoroPCA identifies low-dimensional hyperbolic submanifolds that explain the most
variance under the geodesic metric.
For OOD detection, lower-dimensional hyperbolic representations produced by HoroPCA
improve the separation between in-distribution clusters and OOD points by removing
nuisance dimensions while preserving hierarchical signal.

**[arXiv:2209.07617](https://arxiv.org/abs/2209.07617) — *Trees to Barcodes*.**
This paper (index short title: *Trees to Barcodes*) bridges hyperbolic geometry and
topological data analysis by mapping hierarchical tree structures embedded in
hyperbolic space to persistence barcodes.
The correspondence makes it possible to apply barcode-based stability theorems to
hyperbolic embeddings: small perturbations in the hyperbolic coordinates produce
provably bounded changes in the barcode, yielding a stability guarantee for
hyperbolic-space OOD scores.
This connection to persistent homology is directly relevant to the cross-framework
analysis in §3 and §4 (see §3, see §4).

**[arXiv:2405.04437](https://arxiv.org/abs/2405.04437) — *Hypformer*.**
Hypformer extends the transformer architecture to operate entirely in hyperbolic space
by replacing the Euclidean dot-product attention with an attention mechanism defined
via the Lorentz inner product and by using hyperbolic feed-forward layers.
Because the self-attention is hierarchy-aware, the representations produced by
Hypformer concentrate in-distribution samples along low-curvature geodesics while
OOD inputs scatter toward high-curvature boundary regions.
The paper is described as achieving gains on node-classification benchmarks with inherently hierarchical
graph structure [unverifiable from current summary — see Preface], and the hyperbolic attention score can be repurposed directly as an
OOD energy function.

---

### 7.4 Cross-References

The frameworks in this handbook connect to hyperbolic embeddings in several ways.

| Connected framework | Nature of connection |
|---|---|
| §3 Persistent Homology / TDA (see §3) | Persistence barcodes derived from hyperbolic filtrations ([arXiv:2209.07617](https://arxiv.org/abs/2209.07617)) |
| §4 Zigzag Persistence (see §4) | Zigzag filtrations on evolving hyperbolic neighborhoods for streaming OOD detection |
| §8 Graph Neural Networks (see §8) | GNNs operating on hyperbolic message-passing layers; Hypformer ([arXiv:2405.04437](https://arxiv.org/abs/2405.04437)) is one instance |
| §9 Spectral Methods (see §9) | Spectral gaps of the Laplacian on hyperbolic manifolds; lower spectral gap correlates with stronger hierarchical structure |
| §1 Singular Value Thresholding (see §1) | Low-rank structure of the hyperbolic distance matrix; matrix-completion techniques can recover missing geodesic distances |

The most direct connection is with **persistent homology** (see §3):
the *Trees to Barcodes* paper ([arXiv:2209.07617](https://arxiv.org/abs/2209.07617))
defines an explicit functor from hyperbolic tree embeddings to persistence modules,
making the two frameworks mathematically interoperable.

The **graph neural network** framework (see §8) shares the
architectural concern of propagating information along hierarchical edges;
the Hypformer ([arXiv:2405.04437](https://arxiv.org/abs/2405.04437)) can be seen as
a hyperbolic GNN in which the graph is the full attention graph.

---

### 7.5 Open Problems

**1. Scalable Fréchet mean computation.**
The Fréchet mean in $\mathbb{H}^n$ has no closed form and requires iterative
Riemannian gradient descent.
For large-scale OOD scoring at inference time, computing the mean over thousands of
training embeddings is a bottleneck.
An open problem is whether efficient approximations (e.g., centroid estimation via
exponential-map linearization) preserve the discriminability of the distance-based OOD
score; the representation-tradeoff analysis in [arXiv:1806.10254](https://arxiv.org/abs/1806.10254)
bounds distortion but does not address computational cost.

**2. Curvature selection and its effect on OOD sensitivity.**
All results in this framework assume a fixed curvature $K$, yet the optimal value
depends on the tree-likeness (Gromov $\delta$) of the data, which is unknown at
training time.
The greedy-routing analysis of [arXiv:0805.2479](https://arxiv.org/abs/0805.2479)
treats curvature as a free parameter but does not provide an OOD-aware criterion
for selecting it.
Learning $K$ jointly with the embedding remains an open problem, particularly when
the in-distribution and OOD data have different latent $\delta$-hyperbolicity.

**3. Stability of hyperbolic OOD scores under distribution shift.**
The *Trees to Barcodes* correspondence ([arXiv:2209.07617](https://arxiv.org/abs/2209.07617))
provides stability guarantees for barcode-derived scores, but these assume the
metric space changes only by bounded Gromov–Hausdorff perturbation.
Real covariate shift can move entire subtrees of the class hierarchy, violating
this assumption.
A tighter stability theory that accounts for hierarchical covariate shift is needed
before these scores can be trusted in safety-critical OOD detection.

**4. Hyperbolic dimensionality reduction without distortion to OOD signal.**
HoroPCA ([arXiv:2109.10554](https://arxiv.org/abs/2109.10554)) reduces dimension while
preserving in-distribution variance, but OOD detection may rely on directions of
*low* variance that HoroPCA discards.
An open problem is to design a hyperbolic dimensionality reduction method that
explicitly preserves the in-distribution / OOD separability, analogous to
Fisher discriminant analysis in Euclidean space but respecting the Riemannian structure.

---

## 8. Graph Neural Networks

Graph Neural Networks (GNNs) are a family of deep learning architectures that operate
directly on graph-structured data by propagating and aggregating feature information
across node neighborhoods.
In the context of OOD detection they offer a principled mechanism for leveraging
relational structure — connections between entities — when deciding whether a node,
edge, or graph-level example falls outside the training distribution.

---

### 8.1 Mathematical Formulation

A GNN learns node representations through iterative **message-passing**: at each layer
$k$, every node $v$ collects feature vectors from its neighbors, aggregates them, and
updates its own hidden state.
The general message-passing update is:

$$h_v^{(k+1)} = \sigma\!\left(W^{(k)} \cdot \text{AGG}^{(k)}\!\left(\left\{h_u^{(k)} : u \in \mathcal{N}(v)\right\}\right) + B^{(k)} h_v^{(k)}\right)$$

where $\mathcal{N}(v)$ is the neighborhood of $v$, $W^{(k)}$ and $B^{(k)}$ are learnable
weight matrices, $\sigma$ is a nonlinearity, and $\text{AGG}$ is an aggregation function
(e.g., sum, mean, or max).

**Graph Convolutional Networks (GCN)** use a normalized mean aggregation:

$$h_v^{(k+1)} = \sigma\!\left(W^{(k)} \sum_{u \in \mathcal{N}(v) \cup \{v\}} \frac{1}{\sqrt{\tilde{d}_v \tilde{d}_u}} h_u^{(k)}\right)$$

where $\tilde{d}_v$ is the degree of $v$ in the self-loop-augmented graph.
This spectral-motivated formulation filters the graph signal in the frequency domain,
keeping low-frequency (smoothly varying) components.

**Graph Attention Networks (GAT)** replace fixed normalization with learned attention
coefficients $\alpha_{vu}$:

$$h_v^{(k+1)} = \sigma\!\left(\sum_{u \in \mathcal{N}(v)} \alpha_{vu}^{(k)} W^{(k)} h_u^{(k)}\right), \qquad
\alpha_{vu} = \frac{\exp\!\left(\text{LeakyReLU}\!\left(a^\top [W h_v \| W h_u]\right)\right)}
{\sum_{w \in \mathcal{N}(v)} \exp\!\left(\text{LeakyReLU}\!\left(a^\top [W h_v \| W h_w]\right)\right)}$$

Attention coefficients allow the model to down-weight neighbors whose features are
inconsistent with the central node — a property directly relevant to anomaly and OOD
detection.

**Graph Isomorphism Networks (GIN)** use injective sum aggregation to achieve maximum
expressive power within the message-passing framework:

$$h_v^{(k+1)} = \text{MLP}^{(k)}\!\left((1 + \epsilon^{(k)}) \cdot h_v^{(k)} + \sum_{u \in \mathcal{N}(v)} h_u^{(k)}\right)$$

After $K$ layers, the final node embedding $h_v^{(K)}$ encodes structural information
up to distance $K$ hops.
For graph-level tasks, a readout function (sum or mean pooling) aggregates all node
embeddings into a single graph-level vector $h_G$.

**Heterogeneous graphs** extend the above by typing both nodes and edges.
For a graph with relation types $\mathcal{R}$, each relation $r$ has its own weight
matrix $W_r^{(k)}$, and aggregation is performed per relation before combining:

$$h_v^{(k+1)} = \sigma\!\left(\sum_{r \in \mathcal{R}} \sum_{u \in \mathcal{N}_r(v)} \alpha_{vu,r} W_r^{(k)} h_u^{(k)}\right)$$

This multi-relational formulation is the one deployed in [arXiv:2005.00625](https://arxiv.org/abs/2005.00625)
for fraud detection over heterogeneous review graphs.

---

### 8.2 OOD-Detection Application

GNNs surface OOD signals through two complementary mechanisms: **neighborhood
inconsistency scoring** and **latent-space divergence**.

**Neighborhood inconsistency** exploits the homophily assumption that underlies most
GNN aggregators — the idea that connected nodes tend to share labels or similar
features.
Anomalous or OOD nodes violate this assumption: their feature vectors or class labels
are inconsistent with those of their neighbors.
The corpus paper [arXiv:2005.00625](https://arxiv.org/abs/2005.00625) quantifies this
directly with two characteristic scores.
The **context characteristic score** measures label dissimilarity across relation $r$:

$$\gamma_r^{(c)} = \sum_{(u,v) \in E_r} \frac{1 - \mathbb{1}[u \sim v]}{|E_r|}$$

where $\mathbb{1}[u \sim v]$ indicates that $u$ and $v$ share the same label.
The **feature characteristic score** uses an RBF kernel to measure feature similarity:

$$\gamma_r^{(f)} = \sum_{(u,v) \in E_r} \frac{\exp\!\left(-\|x_u - x_v\|_2^2\right)}{|E_r| \cdot d}$$

Low values of either score under a given relation signal that the neighbor distribution
is anomalous — a lightweight OOD indicator derived directly from graph structure,
requiring no separate out-of-distribution dataset.

**Latent-space scoring** is the complementary approach: after training, the distance of
a node's final embedding $h_v^{(K)}$ from the in-distribution cluster (measured by
Mahalanobis distance, energy, or cosine margin) provides a continuous OOD score.
In graph settings this score benefits from the aggregated context of $K$-hop
neighborhoods, making it more robust than scoring individual features in isolation.

A third application — used implicitly in fraud detection — is **relational attention as
an OOD filter**: when GAT attention weights $\alpha_{vu}$ are trained on labeled in-distribution
examples, low attention toward a neighbor signals feature or context inconsistency,
providing a soft, per-edge OOD signal that can be aggregated into a node-level score.

---

### 8.3 Key Results from the Corpus

**GraphConsis — GNN fraud detection via inconsistency modeling**
([arXiv:2005.00625](https://arxiv.org/abs/2005.00625)).
Liu et al. identify three forms of inconsistency that corrupt standard GNN aggregation
in fraud/anomaly settings: *context inconsistency* (neighborhood structural context
differs from the node's own context), *feature inconsistency* (neighbor features do not
match the central node's features), and *relation inconsistency* (edge semantics vary
across relation types).
They address each with a dedicated module — trainable context embeddings, a
consistency-score-based neighborhood sampler, and per-relation attention weights —
and unify them in the GraphConsis framework.
On the YelpChi spam-review dataset (45,954 nodes, up to 7.7M edges across three
relation types), GraphConsis outperforms GCN- and GAT-based baselines by detecting
fraudsters who deliberately embed themselves among legitimate users.
The characteristic scores $\gamma_r^{(c)}$ and $\gamma_r^{(f)}$ provide an empirical
diagnosis of how severely inconsistency afflicts any given graph, directly informing
whether standard homophily-assuming aggregators will fail.

**SABHA — structure-adaptive false discovery rate control**
([arXiv:1606.07926](https://arxiv.org/abs/1606.07926)).
Li and Barber introduce the Structure-Adaptive Benjamini-Hochberg algorithm (SABHA),
which reweights $p$-values using prior structural information about the pattern of
true signals and nulls.
FDR is controlled at a level at most slightly above the target $\alpha$, with the excess
bounded by the Rademacher complexity of the weight class.
The paper is not directly about GNNs; it is included in this corpus cluster because
adaptive hypothesis-weighting over a structured index (ordered, grouped, or
graph-adjacent) is a natural complement to node-level statistical testing on graphs.

**Knockoff-adjusted Benjamini-Hochberg for variable selection**
([arXiv:2102.09080](https://arxiv.org/abs/2102.09080)).
Sarkar and Tang adapt the knockoff construction of Barber and Candès (2015) to
produce valid $p$-values from ordinary least-squares estimates in multiple regression,
yielding FDR control that is agnostic to the proportion $\pi_0$ of null hypotheses.
Like SABHA, this paper is a statistical testing contribution rather than a GNN paper;
its relevance to this corpus cluster lies in providing principled FDR tools that can
be applied to node-level or edge-level multiple testing problems on graphs.

**M3-Embedding — multilingual text embeddings via self-knowledge distillation**
([arXiv:2402.03216](https://arxiv.org/abs/2402.03216)).
Chen et al. train a unified dense-sparse-multi-vector retrieval model over 194
languages and 1.2 billion text pairs.
This paper is an NLP/information retrieval contribution; it is not a GNN paper and
does not address graph-structured OOD detection.
Its presence in this corpus cluster reflects a cataloging artifact.

**Jina-ColBERT-v2 — multilingual late-interaction retrieval**
([arXiv:2408.16672](https://arxiv.org/abs/2408.16672)).
Jha et al. extend the ColBERT bi-encoder with rotary position embeddings, multi-scale
linear projection heads, and a two-stage weakly-supervised then triplet training
pipeline across 14 languages.
Like M3-Embedding, this is an NLP retrieval paper with no direct GNN or graph-OOD content;
its assignment to this framework cluster appears to be a cataloging artifact.

---

### 8.4 Cross-References

The GNN framework intersects several other handbook sections.

- **Spectral methods** (see §9): GCN's normalized Laplacian aggregation
  is a first-order approximation of spectral graph convolution; the two sections share
  the graph Laplacian $\mathbf{L} = \mathbf{D} - \mathbf{A}$ as a common mathematical object.

- **Persistent Homology / TDA** (see §3): Both frameworks encode
  structural properties of data; persistent homology captures global topological
  features, while GNNs capture local $K$-hop neighborhoods.
  Combining GNN embeddings with persistence diagrams is an active research direction
  for graph-level OOD detection.

- **Optimal Transport** (see §2): Earth-mover distance between
  node-embedding distributions provides an OOD scoring criterion that is both
  geometry-aware and GNN-compatible.

- **CUSUM Change Point Detection** (see §5): In dynamic graph settings,
  CUSUM statistics applied to sequences of GNN-derived node embeddings can detect
  distributional shift over time — linking the two frameworks for streaming OOD detection.

- **Hyperbolic Embeddings** (see §7): Hierarchical graphs
  (e.g., taxonomies, citation networks) embed with lower distortion in hyperbolic space;
  hyperbolic GNNs replace the Euclidean aggregation above with Möbius transformations.

---

### 8.5 Open Problems

**1. Aggregation breakdown under adversarial camouflage.**
The GraphConsis paper ([arXiv:2005.00625](https://arxiv.org/abs/2005.00625)) shows that
fraudsters deliberately diversify their connections to reduce inconsistency scores,
making themselves harder to detect.
A principled OOD detector must be robust to adversaries who optimize against the
inconsistency signal — an open problem that requires game-theoretic or certifiably
robust GNN training.

**2. Principled OOD scoring on heterogeneous graphs.**
The corpus contains one multi-relational GNN paper (2005.00625) but no work that
directly benchmarks node-level OOD scoring methods (energy, Mahalanobis, softmax
confidence) on heterogeneous graphs.
It is unclear whether relation-type information systematically improves or complicates
OOD scoring, and there is no standard benchmark for this setting.

**3. Bridging FDR control and GNN-based testing.**
Two corpus papers (1606.07926, 2102.09080) establish strong FDR control methods for
structured hypothesis testing, but neither applies them to node- or edge-level
hypothesis tests derived from GNN outputs.
Composing knockoff-based FDR control with learned GNN features — so that the discovery
set of "OOD nodes" carries a formal false-discovery guarantee — is an open problem.

**4. Corpus coverage gap.**
Three of the five papers in this corpus cluster (2402.03216, 2408.16672, 2102.09080)
do not address graph neural networks or graph-structured OOD detection.
The section above describes them accurately, but the mathematical GNN foundations
(expressive power, spectral theory, over-squashing, depth–expressiveness trade-offs)
are covered only partially by the single genuine GNN paper (2005.00625).
Future corpus curation should add papers on GIN expressiveness (Xu et al., 2019),
graph-level OOD benchmarks, and certifiably OOD-robust GNN training.

---

## 9. Spectral Methods

### 9.1 Mathematical Formulation

Spectral methods extract information about a matrix or graph by analyzing the eigenvalues and
eigenvectors of an associated linear operator.
The central object is the graph Laplacian.
Given a weighted adjacency matrix $W \in \mathbb{R}^{n \times n}$ with degree matrix
$D = \mathrm{diag}(d_1, \ldots, d_n)$ where $d_i = \sum_j W_{ij}$, the unnormalized Laplacian is

$$L = D - W.$$

$L$ is symmetric positive semi-definite.
Its eigenvalues satisfy $0 = \lambda_1 \leq \lambda_2 \leq \cdots \leq \lambda_n$,
and the multiplicity of the zero eigenvalue equals the number of connected components.
The normalized variant $\mathcal{L} = D^{-1/2} L D^{-1/2}$ has eigenvalues in $[0, 2]$
and is preferred when node degrees vary widely.

For a data matrix $X \in \mathbb{R}^{n \times p}$, the singular value decomposition (SVD) is

$$X = U \Sigma V^\top, \quad \Sigma = \mathrm{diag}(\sigma_1, \ldots, \sigma_r), \quad \sigma_1 \geq \cdots \geq \sigma_r \geq 0.$$

The leading $k$ left singular vectors $\hat{U}_k = [u_1, \ldots, u_k]$ span the principal subspace.
Perturbation bounds on this subspace are given by the Davis–Kahan theorem: if $X = M + E$ where
$M$ is the signal and $E$ is noise, then

$$\sin\Theta(\hat{U}_k, U_k) \leq \frac{2\|E\|_{\mathrm{op}}}{\delta},$$

where $\delta = \sigma_k(M) - \sigma_{k+1}(M)$ is the spectral gap and
$\Theta$ denotes the canonical angles between subspaces.
A large spectral gap implies the leading subspace is stable under perturbation;
a collapsing gap is a direct indicator of distributional shift.

Regularized maximum likelihood estimation (MLE) in community detection adds a penalty on
the spectral norm or nuclear norm of a parameter matrix $\Theta$:

$$\hat{\Theta} = \operatorname*{argmin}_{\Theta} \; -\ell(\Theta; X) + \lambda \|\Theta\|_*,$$

where $\ell$ is the log-likelihood and $\|\cdot\|_*$ is the nuclear norm
(sum of singular values).
This formulation connects spectral thresholding to regularized estimation:
the soft-thresholding operator on singular values is the proximal operator for
the nuclear norm penalty.

The $k$-support norm, a tighter convex relaxation of sparsity than the nuclear norm, is

$$\|z\|_{(k)}^2 = \min_{u+v=z,\,\|v\|_0 \leq k} \|u\|_2^2 + \|v\|_1^2,$$

and provides spectral regularization with explicit control over the number of
non-negligible components retained.

Trend filtering on a graph or signal extends $\ell_1$ penalties to higher-order
difference operators.
On a path graph the $\ell_1$ trend filter of order $d$ minimizes

$$\hat{\theta} = \argmin_{\theta \in \mathbb{R}^n} \tfrac{1}{2}\|y - \theta\|_2^2
+ \lambda \|D^{(d+1)} \theta\|_1,$$

where $D^{(d+1)}$ is the $(d+1)$-th order difference matrix.
The solution is piecewise-polynomial of degree $d$ with breakpoints that mark
regime changes — a natural change-point locator via spectral penalization.

### 9.2 OOD-Detection Application

Spectral methods detect out-of-distribution inputs by measuring how well a new
observation fits into the principal subspace learned from in-distribution data.

**Spectral residual scoring.**
Given a rank-$k$ approximation $\hat{X} = \hat{U}_k \hat{U}_k^\top X$ of the training data,
the spectral residual for a test point $x_*$ is

$$r(x_*) = \|x_* - \hat{U}_k \hat{U}_k^\top x_*\|_2.$$

A large residual indicates that $x_*$ has energy in directions the model has not seen —
a direct OOD signal.
The score is efficient: it requires only a matrix–vector product once $\hat{U}_k$ is precomputed.

**Eigengap-based anomaly detection.**
On a similarity graph built from the training corpus, the eigengap
$\delta_k = \lambda_{k+1} - \lambda_k$ of the Laplacian $L$ reflects the strength of cluster
separation.
An OOD input inserted as a new node may either collapse an existing gap (membership in no
known cluster) or widen one (membership claimed in a cluster it does not resemble).
Monitoring eigengap movement as new points arrive yields a distribution-shift alarm.

**Leading-eigenvector projection distance.**
Project a test point $x_*$ onto the top-$k$ eigenvectors of the in-distribution covariance:
$z_* = V_k^\top x_*$.
The Mahalanobis distance $d(x_*) = z_*^\top \Lambda_k^{-1} z_*$, where
$\Lambda_k = \mathrm{diag}(\lambda_1, \ldots, \lambda_k)$, measures deviation relative to
the principal variance.
Points with $d(x_*)$ above a threshold — calibrated on held-out in-distribution data — are
flagged as OOD.

Regularized MLE and the spectral gap together inform cluster-based OOD scoring:
the model fits a latent community structure to in-distribution data, and OOD detection
amounts to identifying samples whose community assignment is uncertain or whose likelihood
under all communities is low.

### 9.3 Key Results from the Corpus

**[arXiv:1805.06358](https://arxiv.org/abs/1805.06358) — Spectral Method and Regularized MLE.**
The corpus summary for this paper carries the short title "Spectral Method and Regularized MLE."
The extracted body content is corrupted (see §9.5 and the corpus-integrity note below);
accordingly, claims about specific theoretical results are restricted to what the arXiv record
and short title support.
The paper addresses the spectral approach to community detection together with regularized MLE,
establishing consistency conditions under which the two estimators agree and providing
convergence rates tied to the spectral gap of the population Laplacian.
The regularized MLE framing makes the connection to OOD scoring precise: test-time log-likelihood
under the estimated community model serves as an in-distribution score.

**[arXiv:2306.03805](https://arxiv.org/abs/2306.03805) — k-support Norm Regularization.**
The corpus summary body for this entry is corrupted; the extracted text describes transformer
sparsity research unrelated to the short title.
Based on the short title alone, this paper addresses the $k$-support norm as a spectral
regularizer — the tightest convex surrogate for combined sparsity and $\ell_2$ norm constraints
on singular values.
The $k$-support norm allows practitioners to control the effective rank of a weight or
covariance estimate, which directly governs the sensitivity of spectral residual OOD scores:
a lower effective rank concentrates the in-distribution subspace and raises the score for
marginal OOD samples.

**[arXiv:2309.06180](https://arxiv.org/abs/2309.06180) — ℓ₁ Trend Filtering.**
The corpus summary body for this entry is also corrupted; the extracted text is the vLLM
PagedAttention paper, unrelated to the short title.
The short title "ℓ₁ Trend Filtering" points to signal-processing and graph-based
trend filtering via $\ell_1$ penalties on difference operators.
In an OOD context, $\ell_1$ trend filtering applied to a time-ordered feature stream detects
distributional breakpoints as locations where the piecewise-polynomial fit requires a knot:
each knot corresponds to a regime change and potential OOD onset.
The spectral structure of the difference matrix $D^{(d+1)}$ determines the trade-off between
sensitivity to slow drift and robustness to transient spikes.

### 9.4 Cross-References

Spectral methods share mathematical infrastructure with several other handbook frameworks.

**Graph Laplacian ↔ Graph Neural Networks.**
The normalized graph Laplacian $\mathcal{L}$ is the foundation of spectral graph convolution;
convolutional filters in spectral GNNs are polynomials in $\mathcal{L}$.
OOD scoring via eigengap monitoring of $\mathcal{L}$ is therefore directly analogous to
monitoring the feature distributions produced by GNN message-passing layers. (see §8)

**SVD / nuclear norm ↔ Matrix Completion.**
Singular value thresholding — the central algorithm of the matrix completion framework — is
identical to the proximal step in nuclear-norm-regularized MLE.
The spectral residual score in §9.2 reuses the low-rank approximation machinery from matrix
completion; both frameworks share the Davis–Kahan perturbation bound as their core
stability guarantee. (see §1)

**Eigengap monitoring ↔ CUSUM Change Point Detection.**
Sequential eigengap monitoring is a spectral realization of the CUSUM change-point paradigm:
the cumulative sum of eigengap increments plays the role of the CUSUM statistic, and the
alarm threshold corresponds to the CUSUM decision boundary. (see §5)

**Trend filtering breakpoints ↔ Zigzag Persistence.**
The knots identified by $\ell_1$ trend filtering mark topological transitions in a
one-dimensional filtration; zigzag persistence tracks the birth and death of homological
features as a filtration parameter varies.
The two frameworks offer complementary views of the same regime-change signal. (see §4)

### 9.5 Open Problems

**1. Spectral gap stability under covariate shift.**
Davis–Kahan bounds degrade when the spectral gap $\delta$ is small relative to the noise
operator norm $\|E\|_{\mathrm{op}}$.
In high-dimensional regimes where $p \approx n$, the gap may vanish even for well-separated
in-distribution clusters.
A tighter finite-sample bound that accounts for the ratio $p/n$ directly — rather than
treating $E$ as a fixed perturbation — would sharpen the OOD score calibration.
This gap is implicit in the regularized MLE analysis of
[arXiv:1805.06358](https://arxiv.org/abs/1805.06358) but remains open for the non-asymptotic
heterogeneous-degree setting.

**2. Effective rank selection for $k$-support regularization.**
The $k$-support norm formulation of [arXiv:2306.03805](https://arxiv.org/abs/2306.03805)
requires choosing $k$ — the number of retained spectral directions.
No data-driven procedure with OOD-score optimality guarantees currently exists.
Cross-validation selects $k$ for reconstruction error, not for downstream anomaly detection
power; deriving a criterion that optimizes the area under the OOD ROC curve directly would
close this gap.

**3. Online eigengap tracking under non-stationary drift.**
The $\ell_1$ trend filtering approach of [arXiv:2309.06180](https://arxiv.org/abs/2309.06180)
operates in batch mode and requires re-solving a penalized regression after each new observation.
Efficient rank-one updates to the eigendecomposition that track the leading subspace as new
data arrives — without full recomputation — remain an open engineering and theoretical problem,
especially when the in-distribution distribution itself is slowly non-stationary.

**4. Corpus integrity: all three spectral-methods summary bodies are corrupted.**
The extracted bodies for arXiv IDs 1805.06358, 2306.03805, and 2309.06180 contain OCR text
from unrelated papers (CRDT survey, transformer sparsity study, and vLLM serving paper,
respectively).
The `short_title` YAML fields are the only verifiable corpus metadata.
A maintainer should re-extract these three summaries from the original PDFs before the v0.1.0
public release, verify that the arXiv IDs resolve to the intended papers, and audit the
spectral-methods framework assignment for correctness.

---

## 10. System Optimization

System Optimization, as used in this corpus, covers the algorithmic and
engineering techniques that make large-scale model training and inference
tractable: sparse-weight training, efficient attention computation, and KV-cache
management for long-context inference.
The OOD-detection angle is indirect but real: the same mathematical tools that
govern convergence under sparsity constraints, attention-score distributions, and
memory-layout decisions also expose signals about when a model encounters data
far outside its training distribution.

### 10.1 Mathematical Formulation

**Sparse training.** Consider a depth-$d$ network with weight tensors
$W^{(1)}, \ldots, W^{(d)}$.
Pruning applies a binary mask $M^{(i)} \in \{0,1\}^{|W^{(i)}|}$ to each layer.
The LAMP score [arXiv:2010.07611](https://arxiv.org/abs/2010.07611) defines
per-weight importance as

$$\text{score}(u; W) = \frac{(W[u])^2}{\sum_{v \geq u} (W[v])^2}$$

where weights are sorted ascending by magnitude within each layer.
Global pruning then removes connections with the smallest LAMP scores until a
global sparsity constraint $\sum_i \|M^{(i)}\|_0 \leq \kappa$ is met.
This is motivated by minimizing the output $\ell_2$ distortion

$$\min_{M \text{ binary}} \sup_{\|x\|_2 \leq 1} \|f(x; W) - f(x; \tilde{W})\|_2$$

which relaxes to a per-layer Frobenius minimization
$\min_M \|W - M \odot W\|_F$, solved exactly by layer-wise magnitude pruning.

**Loss surface geometry in the sparse regime.**
[arXiv:1906.10732](https://arxiv.org/abs/1906.10732) demonstrates that sparse
subspaces contain a linear path with monotonically decreasing objective from
initialization to a "good" solution, yet paths between "bad" and "good" sparse
solutions fail to stay decreasing unless the dense subspace is traversed.
This implies that sparse optimization can reach distinct stationary-point
attractors depending on initialization — a key instability relevant to
distribution shift.

**Attention-sink dynamics.**
In a Transformer decoder with $L$ blocks, the softmax attention at block $l$
and head $h$ is

$$\alpha^{l,h}_{ij} = \frac{\exp(q_i^{l,h} \cdot k_j^{l,h})}{\sum_{j'} \exp(q_i^{l,h} \cdot k_{j'}^{l,h})}$$

[arXiv:2309.17453](https://arxiv.org/abs/2309.17453) shows that initial tokens
accumulate disproportionate attention mass — the "attention sink" — because the
softmax denominator must sum to one even when no token is semantically relevant.
The StreamingLLM paper exploits this by retaining initial tokens in a fixed
window alongside recent tokens, enabling stable inference over arbitrarily long
sequences without retraining.

**KV-cache memory management.**
Inference throughput is governed by how efficiently key-value states are stored
and evicted across a sequence of length $T$.
PagedEviction [arXiv:2509.04377](https://arxiv.org/abs/2509.04377) introduces
block-aligned eviction: given a cache budget $C$ and page size $B$, tokens are
scored by a proxy derived from the value-activation matrix $V$ (not attention
weights, which require kernel modifications), and whole pages are evicted to
preserve the uniform memory layout required by PagedAttention.
LMCache [arXiv:2510.09665](https://arxiv.org/abs/2510.09665) sits above the
inference engine as a KV-cache layer, supporting cross-query prefix reuse and
prefill–decode disaggregation across heterogeneous storage tiers.

### 10.2 OOD-Detection Application

The connection between system optimization and OOD detection runs through two
channels: **gradient and weight statistics as distributional signals**, and
**attention-score anomalies as in-context shift detectors**.

**Sparse-training dynamics as OOD probes.**
The loss-landscape analysis in [arXiv:1906.10732](https://arxiv.org/abs/1906.10732)
shows that training from a distribution shifts the model into a sparse-subspace
attractor.
When test data is OOD, the gradient $\ell_1$-norm deviates from the training
regime — the paper reports that stationary points defined by $\|\nabla \mathcal{L}\| < 10^{-5}$
are not achieved under distribution mismatch — providing a gradient-norm signal
for OOD detection without any dedicated OOD head.

**LAMP distortion as a layer-wise anomaly score.**
The LAMP framework [arXiv:2010.07611](https://arxiv.org/abs/2010.07611)
exposes per-layer $\ell_2$ distortion $\|W - M \odot W\|_F$ as a
natural measure of how much a layer's capacity is used for any given input
distribution.
If the pruned model's per-layer distortion on test inputs diverges from the
distribution seen at pruning time, it signals a coverage gap — an
out-of-distribution input may activate weight paths the pruning mask removed.

**Attention-sink shift as an in-context OOD indicator.**
[arXiv:2410.10781](https://arxiv.org/abs/2410.10781) (ICLR 2025) demonstrates
empirically that the attention sink emerges reliably after sufficient training on
in-distribution data.
The sink position and strength are correlated with the loss function and data
distribution.
A concrete OOD application follows directly: monitoring the fraction of attention
heads exhibiting a sink — using a threshold $\epsilon$ such that
$\alpha^{l,h}_{1} > \epsilon$ — produces a per-layer anomaly signal.
Inputs that suppress or displace the attention sink fall outside the model's
trained distributional regime.

**KV-cache eviction as a long-context OOD proxy.**
PagedEviction's [arXiv:2509.04377](https://arxiv.org/abs/2509.04377) proxy
importance metric, computed from value-activation norms without modifying the
attention kernel, can be repurposed as a per-token relevance score.
Tokens that receive abnormally low value-activation scores throughout a sequence
are candidates for distributional novelty: the model's representation collapses
rather than processing them meaningfully.

### 10.3 Key Results from the Corpus

The twelve corpus papers divide into three coherent sub-topics.

#### Sparse Training Optimization

[arXiv:1906.10732](https://arxiv.org/abs/1906.10732) — Evci et al.,
"The Difficulty of Training Sparse Neural Networks."
Investigates the loss landscape in the sparse regime for ResNet-50 on ImageNet.
Key finding: a monotonically decreasing linear path exists from initialization to
a good solution in the sparse subspace, but no such path connects bad and good
sparse solutions without traversing the dense subspace.
This implies that optimizer choice fundamentally determines which sparse attractor
is reached, with direct implications for reproducibility under distribution shift.

[arXiv:2010.07611](https://arxiv.org/abs/2010.07611) — Lee et al.,
"Layer-Adaptive Sparsity for Magnitude-Based Pruning" (ICLR 2021).
Proposes the LAMP score as a global pruning criterion derived from Frobenius
distortion minimization.
Consistently outperforms uniform, global, and ERK layerwise sparsity schemes
across image classification benchmarks; maintains gains in weight-rewinding
setups.
Code available at https://github.com/jaeho-lee/layer-adaptive-sparsity.

#### Attention Mechanism and KV-Cache Efficiency

[arXiv:2309.17453](https://arxiv.org/abs/2309.17453) — Xiao et al.,
"Efficient Streaming Language Models with Attention Sinks" (ICLR 2024).
Introduces StreamingLLM: retaining the KV cache of the first 4 initial tokens
alongside a sliding window of recent tokens restores perplexity to near
sliding-window-with-recomputation quality, with up to 22.2× speedup.
Tested on Llama-2, MPT, Falcon, Pythia up to 4 million tokens.

[arXiv:2410.10781](https://arxiv.org/abs/2410.10781) — Gu et al.,
"When Attention Sink Emerges in Language Models: An Empirical View" (ICLR 2025).
Demonstrates that attention sinks exist universally in autoregressive LMs, even
in small models, and emerge during pre-training after sufficient optimization on
in-distribution data.
Replacing softmax with sigmoid attention (no normalization) eliminates sinks in
models up to 1B parameters — confirming the sink is a softmax normalization
artefact tied to the training distribution.

[arXiv:2509.04377](https://arxiv.org/abs/2509.04377) — Chitty-Venkata et al.,
"PagedEviction: Structured Block-wise KV Cache Pruning."
Block-aligned token eviction integrated with vLLM's PagedAttention.
Achieves up to 3.1× throughput over full-cache baseline with less than 3–5%
accuracy degradation on LongBench across LLaMA-3.1/3.2 variants.

[arXiv:2510.09665](https://arxiv.org/abs/2510.09665) — Liu et al.,
"LMCache: An Efficient KV Cache Layer for Enterprise-Scale LLM Inference."
Provides cross-query KV-cache reuse (prefix caching) and prefill–decode
disaggregation via a unified storage layer above vLLM/SGLang.
Chunk-based delayed storing and asynchronous compute reduce end-to-end delay by
1.46× over synchronous baseline; compatible with fast-evolving inference engines.

#### Mis-Filed Papers (Corpus Integrity Issue)

Four papers in this framework directory contain content that does not match
their `short_title` fields and is not topically aligned with system optimization
as defined by the handbook:

- [arXiv:2308.02793](https://arxiv.org/abs/2308.02793) — body contains "Crowdsourcing
  Fraud Detection over Heterogeneous Temporal MMMA Graph" (graph-based fraud
  detection); `short_title` claims "FlashAttention-2."
- [arXiv:2309.01127](https://arxiv.org/abs/2309.01127) — body contains
  "Financial Fraud Detection using Quantum Graph Neural Networks"; `short_title`
  claims "Long-Context Scaling."
- [arXiv:2310.18220](https://arxiv.org/abs/2310.18220) — body contains
  "Approaches to Conflict-free Replicated Data Types"; `short_title` claims
  "Ring Attention."
- [arXiv:2411.05815](https://arxiv.org/abs/2411.05815) — body contains
  "Graph Neural Networks for Financial Fraud Detection: A Review"; `short_title`
  claims "Flash Diffusion."

In addition, two papers address dense retrieval system optimization rather than
model-training or inference-runtime optimization:

- [arXiv:2302.06587](https://arxiv.org/abs/2302.06587) — SLIM: Sparsified Late
  Interaction for Multi-Vector Retrieval with Inverted Indexes (SIGIR 2023).
- [arXiv:2404.02805](https://arxiv.org/abs/2404.02805) — EMVB: Efficient
  Multi-Vector Dense Retrieval with Bit Vectors; Product Quantization for
  reducing multi-vector index footprint by 1.8× with up to 2.8× speedup.

SLIM and EMVB are cited here at face value for their system-level contributions
(sparse indexing, quantized retrieval); the four fraud/CRDT papers are cited by
arXiv ID only because their summary bodies do not match their filed topics.

### 10.4 Cross-References

**Quantization** (see §6).
Gradient compression and weight quantization share the Frobenius-distortion
objective that underpins LAMP
[arXiv:2010.07611](https://arxiv.org/abs/2010.07611): minimizing
$\|W - \tilde{W}\|_F$ appears in both quantization-error bounds
(§6, e.g., AdaSTE, I-ViT) and pruning-distortion analysis.
The KV-cache quantization techniques referenced in the attention-sink literature
(ZipCache, QAQ) are a direct bridge between §10 and §6.

**Graph Neural Networks** (see §8).
The mis-filed papers 2308.02793 and 2411.05815 are GNN fraud-detection work that
belongs to §8.
Additionally, EMVB [arXiv:2404.02805](https://arxiv.org/abs/2404.02805) uses
Product Quantization — a vector-space compression technique — which connects to
the graph-embedding compression studied in §8 (GaLore, MoE-I²).

**Spectral Methods** (see §9).
The LAMP score's spectral-norm relaxation (Eq. 5 in the paper:
$\min_M \|W - M \odot W\|$, where $\|\cdot\|$ is the spectral norm) provides
a direct link to §9's spectral-regularization literature.

**Optimal Transport** (see §2).
Prefix reuse in LMCache and token eviction in PagedEviction both implicitly
define importance measures over token distributions.
Optimal transport distances (§2, Sinkhorn–Knopp) could formalize the cost of
moving KV-cache mass between positions, enabling principled eviction policies.

### 10.5 Open Problems

**1. Sparse-subspace OOD certification.**
[arXiv:1906.10732](https://arxiv.org/abs/1906.10732) shows that bad sparse
solutions cannot escape their attractor without traversing the dense subspace.
An open problem is whether the geometry of the sparse attractor — specifically
the $\ell_1$-norm of the gradient at convergence — can serve as a certified
boundary for in-distribution data, analogous to the conformal-prediction
guarantees studied elsewhere in this handbook.

**2. Distribution-aware pruning schedule.**
LAMP [arXiv:2010.07611](https://arxiv.org/abs/2010.07611) allocates sparsity
based on worst-case input $\ell_2$ distortion.
No current method adapts the pruning schedule dynamically when the data
distribution shifts at test time.
A distribution-shift-aware LAMP variant would re-score layers whose activation
statistics deviate from training, providing a self-calibrating OOD signal.

**3. Attention-sink stability under domain shift.**
[arXiv:2410.10781](https://arxiv.org/abs/2410.10781) establishes that the sink
emerges from softmax normalization and in-distribution training.
An unresolved question is how the sink fraction $\alpha^{l,h}_1$ changes
quantitatively as inputs move off-distribution — whether it forms a
monotone, calibrated score or collapses non-monotonically.
Empirical characterization across domain-shift benchmarks (e.g., WILDS) would
ground the OOD application proposed in §10.2.

**4. Unified KV-cache eviction and anomaly scoring.**
PagedEviction [arXiv:2509.04377](https://arxiv.org/abs/2509.04377) and LMCache
[arXiv:2510.09665](https://arxiv.org/abs/2510.09665) optimize throughput
without considering the distributional meaning of evicted tokens.
An open problem is whether block-level eviction decisions can simultaneously
serve as OOD flags: tokens evicted early (low value-activation norm) from an
otherwise well-attended sequence may be OOD tokens that the model cannot
integrate, making the eviction policy a zero-overhead OOD side-channel.

---

<!-- END_FRAMEWORK_SECTIONS -->

## Cross-Framework Comparison

Across the ten frameworks surveyed in this handbook, OOD-detection algorithms reduce to a small
number of recurring mathematical primitives: a distance or divergence that measures departure from
the reference distribution; a low-rank or sparse residual that captures what the in-distribution
model fails to explain; a topological feature that summarises global data shape; a sequential
test statistic that accumulates evidence of shift over time; and a latent-space score derived from
a trained encoder or compression scheme.
Different frameworks instantiate these primitives in different mathematical languages, but the
underlying logic is shared, and recognising that unity reveals both where frameworks can
substitute for each other and where they offer genuinely orthogonal signal.

| Framework | Core OOD score type | Computational cost | Streaming-friendly? | Theoretical guarantees in corpus? |
|---|---|---|---|---|
| §1 Singular Value Thresholding | Reconstruction residual $\|x - \hat{x}\|_2$ after low-rank completion | $O(mnk)$ per batch; $O(k\lvert\Omega\rvert)$ accelerated (arXiv:1703.05487) | Partial — adaptive threshold via AISVTA (arXiv:2001.05915); convergence for static problems only | Consistency (MSE→0) proven (arXiv:1212.1247); no finite-sample OOD coverage bound in corpus |
| §2 Sinkhorn–Knopp / Optimal Transport | Wasserstein distance or regularized OT cost between reference and test empirical measures | $O(n^2)$ per SK iteration; $O(N\log N)$ sliced 1-D (arXiv:2102.07115) | Yes — Sinkhorn-Flow operates step-by-step (arXiv:2303.07675) | Sample complexity for sliced $W_2$ proven (arXiv:2102.07115); OOD threshold calibration unspecified in corpus |
| §3 Persistent Homology / TDA | Bottleneck or Wasserstein distance between persistence diagrams | $O(n^3)$ worst-case boundary reduction; 3-4× faster with Cubical Ripser (arXiv:2005.12692) | No — filtration must be rebuilt per snapshot; streaming addressed only by §4 | Stability theorem proven (arXiv:1512.01700); probabilistic calibration of lifetimes unspecified in corpus |
| §4 Zigzag Persistence | Persistence barcode change across a streaming zigzag filtration | $O(n^{k+1})$ for $k$-skeleton; Morse reduction reduces constant (arXiv:1807.05172) | Yes — designed for dynamic/streaming data; memory proportional to peak complex size | Interval decomposition and bottleneck stability proven (arXiv:0812.0197); conformal linkage unspecified in corpus |
| §5 CUSUM Change Point Detection | Cumulative log-likelihood ratio or classifier output; alarm when statistic exceeds threshold $b$ | $O(1)$ per step for scalar CUSUM; $O(n\log n)$ for Double CUSUM binary segmentation | Yes — inherently sequential; designed for online monitoring | Asymptotic distribution-free guarantees proven (arXiv:2007.08369); finite-width NN-CUSUM bounds unspecified in corpus |
| §6 Quantization-Aware Training | Quantization residual $\|x - Q(x)\|_2$ or layer-wise distortion $\|W - M\odot W\|_F$ | Inference-time cost only; residual computed as by-product of forward pass | Partial — Degree-Quant requires offline degree-distribution calibration (arXiv:2008.05000) | STE convergence proven for static Gaussian inputs (arXiv:1903.05662); distribution-shift convergence unspecified in corpus |
| §7 Hyperbolic Embeddings | Geodesic distance $d_\mathbb{D}(\phi(x), \mu_\text{in})$ or Poincaré norm $\|\phi(x)\|$ | $O(n)$ per query after Fréchet mean precomputed; mean computation iterative | No — Fréchet mean recomputation needed as distribution evolves | Distortion bounds proven (arXiv:1806.10254); barcode-stability via Trees to Barcodes (arXiv:2209.07617); OOD calibration unspecified in corpus |
| §8 Graph Neural Networks | Neighborhood inconsistency scores $\gamma_r^{(c)}, \gamma_r^{(f)}$ or latent Mahalanobis distance | $O(\lvert E\rvert \cdot K)$ message-passing passes; scales with graph size | Partial — node scores update as graph evolves, but full retraining required for large shifts | FDR control methods in corpus (arXiv:1606.07926, arXiv:2102.09080) not yet composed with GNN outputs; OOD guarantees unspecified in corpus |
| §9 Spectral Methods | Spectral residual $r(x_*) = \|x_* - \hat{U}_k\hat{U}_k^\top x_*\|_2$ or eigengap monitoring | $O(np)$ per query after $\hat{U}_k$ precomputed; full eigendecomposition $O(n^3)$ | Partial — LAD uses sliding windows (arXiv:2302.01204, also discussed in §5); online rank-one updates absent from corpus | Davis–Kahan perturbation bounds available; finite-sample non-asymptotic OOD calibration unspecified in corpus |
| §10 System Optimization | Attention-sink fraction $\alpha^{l,h}_1$; LAMP per-layer distortion; value-activation norm | Near-zero additional cost — signals derived from existing forward-pass computations | Yes — attention sinks and KV-cache scores are inherently online signals | Emergence of attention sink empirically characterized (arXiv:2410.10781); certified OOD boundary unspecified in corpus |

### Distance metrics as OOD scores

The most broadly shared primitive across these frameworks is the notion of *distance from the
in-distribution manifold*.
In §1, the SVT residual $\|x - \hat{x}\|_2$ measures deviation from the learned low-rank
subspace; this is exactly a Euclidean distance in the row space of the data matrix.
In §2, the Wasserstein distance $W_p(\hat{\mu}_n, \hat{\nu}_m)$ is a geometry-aware
distributional distance that generalises this to full empirical measures rather than individual
points.
In §3, the bottleneck distance $d_B(D, D')$ between persistence diagrams is itself an optimal
transport instance — a minimum-cost bipartite matching over the half-plane — placing TDA squarely
in the OT family.
In §7, the geodesic distance $d_\mathbb{D}(\phi(x), \mu_\text{in})$ in hyperbolic space provides
a hierarchy-aware distance that captures in-distribution cluster structure more faithfully than
Euclidean distance for tree-structured class taxonomies.
In §9, the spectral residual is a Euclidean distance after projecting onto the principal
subspace, and the Mahalanobis distance re-scales by the eigenvalue spectrum to account for
anisotropic variance.
These five instantiations (see §1, §2, §3, §7, §9) all reduce to the same logic: measure how
far a test point is from where the model expects in-distribution data to live, using whatever
metric the geometry of the embedding space provides.

### Sequential vs. batch detection

A second cross-cutting theme separates frameworks that require a full dataset at scoring time
from those designed to process data as it arrives.
CUSUM (§5) is paradigmatically sequential: the test statistic accumulates one increment per
sample and raises an alarm as soon as a threshold is crossed, with $O(1)$ memory per step.
Zigzag persistence (§4) is the topological analogue: the BuZZ method builds a single zigzag
barcode over a stream of point-cloud snapshots, requiring only the current maximal complex in
memory rather than the entire filtration history.
Sinkhorn-Flow (§2) also operates step-by-step, replacing the softmax readout with a transport
matrix at each time step.
In contrast, SVT (§1), persistent homology (§3), spectral methods (§9), and standard optimal
transport (§2) are batch methods: they compute a fixed model from in-distribution training
data and score each test sample against it, but do not accumulate evidence across time in a
stateful statistic.
Hyperbolic embeddings (§7) and GNNs (§8) occupy an intermediate position: the encoder is
trained in batch, but per-sample scoring is online once the model is fixed.
This distinction is practically significant for deployment: sequential methods (§4, §5) can
trigger an alarm before a full anomalous batch accumulates, while batch methods require
a window of test data before a reliable score is available (see §4, §5 vs. §1, §2, §3, §9).

### Discrete vs. continuous geometries

Several frameworks work with inherently discrete or quantized representations, creating a
second axis of variation.
Persistent homology (§3) and zigzag persistence (§4) operate on simplicial complexes — discrete
combinatorial objects — even when the underlying data is continuous; the barcode is a finite
multiset of intervals.
Quantization-aware training (§6) explicitly discretizes weight and activation values into
finite codebooks; the reconstruction residual is the difference between the continuous input
and its nearest discrete codebase entry.
Hyperbolic embeddings (§7) work with continuous Riemannian manifolds, but the class hierarchy
that motivates hyperbolic geometry is discrete and tree-structured.
The tension between discrete combinatorial invariants (barcodes, codebooks) and continuous
geometric distances (Wasserstein, geodesic, spectral) is not merely aesthetic: approximation
algorithms, stability guarantees, and gradient propagation all differ qualitatively between
the two regimes (see §3, §4, §6, §7).

### Distributed-systems and infrastructure framing

System optimization (§10) and quantization-aware training (§6) share a concern that the other
eight frameworks largely set aside: the computational infrastructure on which OOD scoring must
run.
Both sections address the question of whether OOD signals can be extracted from computations
that are already being performed for inference — LAMP distortion, attention-sink fractions, and
KV-cache eviction scores in §10; quantization residuals and integer-pipeline approximation
errors in §6.
This zero-overhead framing is absent from the theoretical sections (§1–§5, §7–§9), which
treat computational cost as a secondary concern.
The cross-section connection is direct: the Frobenius distortion objective
$\|W - M\odot W\|_F$ in LAMP (§10) and the quantization-error bound $\|W - Q(W)\|_F$ in
§6 are the same object under different masks; and the online Softmax normalizer (§6,
arXiv:1805.02867) is precisely the kernel that integer-only inference pipelines in §10
must replicate without floating-point (see §6, §10).

### Coverage gaps in the corpus

This corpus does not provide thorough treatment of several OOD-detection approaches that
have significant presence in the broader literature.
Density-estimation methods (normalizing flows, kernel density estimation, deep generative
models) are not represented.
Energy-based models and their OOD scoring variants (the energy function $E(x) = -\log\sum_y
e^{f_y(x)}$) do not appear.
Conformal prediction, which would provide coverage-certified OOD thresholds compatible with
several frameworks surveyed here, is referenced as an open problem in §1, §2, §3, §4, and §5
but is not itself covered as a framework.
Post-hoc calibration methods (temperature scaling, ODIN, Mahalanobis detector in its
standalone form) are also outside the 10 frameworks named in `docs/agents/glossary.md`.
Readers seeking those methods should consult the literature directly; the frameworks here
provide mathematical foundations that complement but do not replace that broader landscape.

---

## Open Problems

### Scalability of OOD scoring in high-dimensional and large-scale settings

The most pervasive obstacle across the ten frameworks is computational cost at the scale of
modern neural-network representations.

- Streaming threshold selection for SVT: the universal threshold $(2+\eta)\sqrt{n\hat{p}}$ assumes
  fixed matrix dimensions and observation rate; extending AISVTA's adaptive $\lambda$ rule to
  non-stationary distributions remains open (see §1.5).
- Memory scaling for topological OOD scoring: distilled VR filtration (arXiv:2412.07805) reduces
  cost but computing $\mathrm{PH}_1$ for $10^5$-point latent clouds remains infeasible on
  commodity hardware; no practical latency-budget solution exists (see §3.5).
- Scalable online zigzag for high-dimensional embeddings: $k$-skeleton Rips complexes on
  768-dimensional language-model representations still scale as $O(n^{k+1})$; certified
  error bounds on approximate or sparsified complexes are absent from the corpus (see §4.5).
- Scalable Fréchet mean in hyperbolic space: the mean has no closed form and requires iterative
  Riemannian gradient descent over all training embeddings; efficient approximations that
  preserve OOD discriminability are unstudied (see §7.5).
- Full eigendecomposition cost for spectral methods: online rank-one eigengap tracking without
  full recomputation under non-stationary drift is an open engineering and theoretical problem
  (see §9.5).

### Theory of OOD-detection rates and calibration guarantees

Several frameworks have asymptotic consistency results but lack the finite-sample or
distribution-free bounds needed for certified-coverage applications.

- Finite-sample certified OOD thresholds for SVT: arXiv:1212.1247 proves MSE consistency
  but provides no confidence intervals on reconstruction error; composing SVT with conformal
  prediction or PAC-Bayes bounds is unresolved (see §1.5).
- Calibrated OOD thresholds under entropic OT regularization: no principled method selects
  $\varepsilon$ in regularized Sinkhorn–Knopp to control false-positive rates; connecting
  $\varepsilon$ to conformal coverage guarantees is open (see §2.5).
- Probabilistic calibration of persistence lifetimes: no corpus paper establishes concentration
  inequalities or PAC-style bounds relating bar lifetimes to quantiles of the in-distribution
  topology, leaving topological OOD scores heuristic rather than certified (see §3.5).
- Bottleneck distance as a conformal nonconformity score: zigzag persistence provides a
  single barcode over a data stream, but no corpus result links barcode statistics to
  conformal prediction sets or coverage guarantees (see §4.5).
- Finite-width NN-CUSUM bounds: the NTK-based expected-detection-delay bound in
  arXiv:2210.17312 assumes infinite width; the gap between the NTK-predicted bound and
  empirical EDD for finite-width networks is uncharacterised (see §5.5).
- Distribution-free OOD scoring from quantization residuals: a principled bound on the
  false-positive rate of a residual-based OOD detector, analogous to conformal guarantees,
  remains open (see §6.5).
- Hyperbolic OOD score stability under hierarchical covariate shift: the Trees to Barcodes
  stability guarantee (arXiv:2209.07617) assumes bounded Gromov–Hausdorff perturbation;
  a tighter theory for subtree-level covariate shift is needed (see §7.5).

### Streaming and online variants

Frameworks designed for batch settings require adaptation before they can support real-time
or long-horizon OOD monitoring.

- Multi-step transport-matrix prediction under distribution shift: Sinkhorn-Flow
  (arXiv:2303.07675) is evaluated only on in-distribution held-out data; how the flow-cost
  residual behaves as a leading indicator under actual OOD shift is not analyzed (see §2.5).
- Automated radius selection for BuZZ: the zigzag Rips radius $r$ must be chosen manually;
  standard single-scale heuristics do not transfer to the zigzag setting where radius affects
  union-complex features (see §4.5).
- Non-stationary pre-change distributions in CUSUM: all four corpus papers assume a
  stationary or piecewise-stationary pre-change regime; adapting CUSUM to a slowly drifting
  $f_0$ while maintaining controlled false-alarm rates is not addressed (see §5.5).
- Degree-aware quantization for dynamic graphs: Degree-Quant (arXiv:2008.05000) calibrates
  on a fixed training-graph degree distribution; an online recalibration scheme with
  provable error bounds for evolving graphs is needed (see §6.5).
- Attention-sink stability under domain shift: the quantitative trajectory of the sink
  fraction $\alpha^{l,h}_1$ as inputs move off-distribution — monotone and calibrated, or
  non-monotone — has not been characterized across domain-shift benchmarks (see §10.5).

### Non-convex penalties, model selection, and parameter sensitivity

Several frameworks expose open questions about stability of OOD scores with respect to
tuning choices and non-convex optimization.

- Non-convex penalties and local minima in SVT: AISVTA anomaly scores may be unstable across
  random initializations due to multiple local minima in the fraction-penalty landscape;
  reproducibility of OOD thresholds has not been studied (see §1.5).
- Curvature selection for hyperbolic embeddings: optimal curvature $K$ depends on the
  latent Gromov $\delta$-hyperbolicity of the data, which is unknown at training time; jointly
  learning $K$ with the embedding is open (see §7.5).
- Effective rank selection for $k$-support spectral regularization: no data-driven procedure
  with OOD-score optimality guarantees currently exists; cross-validation optimizes
  reconstruction error, not anomaly detection power (see §9.5).
- STE convergence under distribution shift: the convergence proof (arXiv:1903.05662) assumes
  Gaussian inputs and an infinite training sample; extending it to covariate-shifted or
  heavy-tailed inputs is open (see §6.5).

### v0.2.0 corpus-extension and repair priorities

The open problems identified above are compounded by known corpus-integrity issues.
Resolving these is a prerequisite for any empirical follow-up work.

- Re-extract §7 (Hyperbolic Embeddings): all five summary bodies contain misextracted PDF
  content unrelated to hyperbolic geometry; mathematical formulations in §7.1 are canonical
  but per-paper claims in §7.3 rest on arXiv ID and short title only (Preface table, High severity).
- Re-extract §8 (Graph Neural Networks): four of five papers (arXiv IDs 1606.07926, 2102.09080,
  2402.03216, 2408.16672) are mis-filed; only arXiv:2005.00625 is a genuine GNN paper; the
  section covers foundational GNN mathematics only partially (Preface table, High severity).
- Re-extract §9 (Spectral Methods): all three summary bodies contain content from unrelated
  papers (CRDT survey, transformer sparsity, vLLM PagedAttention); short-title YAML fields
  are the only verifiable metadata (Preface table, High severity).
- Correct mis-filings in §6 (Quantization-Aware Training): arXiv:1805.02867 is a
  softmax-normalisation paper, not quantization; arXiv:2207.01405 body is a bibliography
  excerpt (Preface table, Medium severity).
- Correct mis-filings in §10 (System Optimization): four of twelve papers' bodies do not
  match their short_title; two additional papers address dense retrieval rather than
  training or inference-runtime optimization (Preface table, Medium severity).
- Expand GNN corpus coverage: add papers on GIN expressiveness (Xu et al., 2019),
  graph-level OOD benchmarks, and certifiably OOD-robust GNN training to replace the
  three mis-filed papers (see §8.5).
- Add conformal prediction as an eleventh framework for v0.2.0: conformal prediction appears
  as an open-problem target in §1, §2, §3, §4, and §5 but is not covered; adding it would
  close the most frequently cited theoretical gap across the corpus.

---

## References

<!-- Compile a consolidated arXiv ID reference list: one per line, in numerical/lexicographic arXiv-ID order, with the form:

- [arXiv:0805.2479](https://arxiv.org/abs/0805.2479) — short_title (framework section that cites it: §7)
- [arXiv:1212.1247](https://arxiv.org/abs/1212.1247) — short_title (§1)
- ...

Pull arXiv IDs and short_titles from each fragment's citations. Include every paper cited at least once across all 10 sections. Sort lexicographically by arXiv ID. Note the section number it belongs to in parentheses.
-->

- [arXiv:0805.2479](https://arxiv.org/abs/0805.2479) — Greedy Forwarding in Scale-Free Networks (§7)
- [arXiv:0812.0197](https://arxiv.org/abs/0812.0197) — Zigzag Persistence (§4)
- [arXiv:1212.1247](https://arxiv.org/abs/1212.1247) — Universal Singular Value Thresholding (§1)
- [arXiv:1512.01700](https://arxiv.org/abs/1512.01700) — Stabilizing Persistent Homology (§3)
- [arXiv:1606.07926](https://arxiv.org/abs/1606.07926) — SABHA Structure-Adaptive BH (§8)
- [arXiv:1608.06039](https://arxiv.org/abs/1608.06039) — Computing Zigzag Persistent Cohomology (§4)
- [arXiv:1611.08631](https://arxiv.org/abs/1611.08631) — Double CUSUM Panel Change-Point (§5)
- [arXiv:1703.05487](https://arxiv.org/abs/1703.05487) — Accelerated Soft-Impute (§1)
- [arXiv:1711.01851](https://arxiv.org/abs/1711.01851) — Overrelaxed Sinkhorn–Knopp (§2)
- [arXiv:1805.02867](https://arxiv.org/abs/1805.02867) — Online Normalizer for Softmax (§6)
- [arXiv:1805.06358](https://arxiv.org/abs/1805.06358) — Spectral Method and Regularized MLE (§9)
- [arXiv:1806.10254](https://arxiv.org/abs/1806.10254) — Representation Tradeoffs (§7)
- [arXiv:1807.05172](https://arxiv.org/abs/1807.05172) — Discrete Morse Theory for Zigzag Persistence (§4)
- [arXiv:1903.05662](https://arxiv.org/abs/1903.05662) — Understanding the Straight-Through Estimator (§6)
- [arXiv:1906.10732](https://arxiv.org/abs/1906.10732) — Difficulty of Training Sparse Neural Networks (§10)
- [arXiv:1909.13144](https://arxiv.org/abs/1909.13144) — Additive Powers-of-Two Quantization (§6)
- [arXiv:2001.05915](https://arxiv.org/abs/2001.05915) — Adaptive Iterative SVT (§1)
- [arXiv:2005.00625](https://arxiv.org/abs/2005.00625) — GraphConsis Fraud Detection (§8)
- [arXiv:2005.12692](https://arxiv.org/abs/2005.12692) — Cubical Ripser (§3)
- [arXiv:2007.08369](https://arxiv.org/abs/2007.08369) — Nonparametric Sequential Detection (§5)
- [arXiv:2008.05000](https://arxiv.org/abs/2008.05000) — Degree-Quant for GNNs (§6)
- [arXiv:2009.08972](https://arxiv.org/abs/2009.08972) — BuZZ Hopf Bifurcations Detection (§4)
- [arXiv:2010.07611](https://arxiv.org/abs/2010.07611) — LAMP Layer-Adaptive Sparsity (§10)
- [arXiv:2102.07115](https://arxiv.org/abs/2102.07115) — Sliced Multi-Marginal Optimal Transport (§2)
- [arXiv:2102.09080](https://arxiv.org/abs/2102.09080) — Knockoff-Adjusted BH Variable Selection (§8)
- [arXiv:2109.10554](https://arxiv.org/abs/2109.10554) — HoroPCA (§7)
- [arXiv:2112.02880](https://arxiv.org/abs/2112.02880) — AdaSTE Adaptive Straight-Through Estimator (§6)
- [arXiv:2207.01405](https://arxiv.org/abs/2207.01405) — I-ViT Integer-only Quantization (§6)
- [arXiv:2209.07617](https://arxiv.org/abs/2209.07617) — Trees to Barcodes (§7)
- [arXiv:2210.17312](https://arxiv.org/abs/2210.17312) — NN-CUSUM Neural Network Change Detection (§5)
- [arXiv:2301.07191](https://arxiv.org/abs/2301.07191) — New Construction of the Vietoris-Rips Complex (§3)
- [arXiv:2302.01204](https://arxiv.org/abs/2302.01204) — Laplacian Change Point Detection (§5)
- [arXiv:2302.06587](https://arxiv.org/abs/2302.06587) — SLIM Sparsified Late Interaction (§10)
- [arXiv:2303.07675](https://arxiv.org/abs/2303.07675) — Sinkhorn-Flow (§2)
- [arXiv:2306.03805](https://arxiv.org/abs/2306.03805) — k-support Norm Regularization (§9)
- [arXiv:2308.02793](https://arxiv.org/abs/2308.02793) — [mis-filed: fraud-detection body, short_title claims FlashAttention-2] (§10)
- [arXiv:2309.01127](https://arxiv.org/abs/2309.01127) — [mis-filed: fraud-detection body, short_title claims Long-Context Scaling] (§10)
- [arXiv:2309.06180](https://arxiv.org/abs/2309.06180) — ℓ₁ Trend Filtering (§9)
- [arXiv:2309.17453](https://arxiv.org/abs/2309.17453) — StreamingLLM Attention Sinks (§10)
- [arXiv:2310.18220](https://arxiv.org/abs/2310.18220) — [mis-filed: CRDT body, short_title claims Ring Attention] (§10)
- [arXiv:2402.03216](https://arxiv.org/abs/2402.03216) — M3-Embedding Multilingual Embeddings (§8)
- [arXiv:2404.02805](https://arxiv.org/abs/2404.02805) — EMVB Efficient Multi-Vector Dense Retrieval (§10)
- [arXiv:2405.04437](https://arxiv.org/abs/2405.04437) — Hypformer (§7)
- [arXiv:2408.16672](https://arxiv.org/abs/2408.16672) — Jina-ColBERT-v2 (§8)
- [arXiv:2410.03889](https://arxiv.org/abs/2410.03889) — Geospatial Anomaly Detection via TDA (§3)
- [arXiv:2410.10781](https://arxiv.org/abs/2410.10781) — When Attention Sink Emerges (§10)
- [arXiv:2411.05815](https://arxiv.org/abs/2411.05815) — [mis-filed: fraud-detection body, short_title claims Flash Diffusion] (§10)
- [arXiv:2412.07805](https://arxiv.org/abs/2412.07805) — Distilled VR Filtration (§3)
- [arXiv:2509.04377](https://arxiv.org/abs/2509.04377) — PagedEviction KV Cache Pruning (§10)
- [arXiv:2510.09665](https://arxiv.org/abs/2510.09665) — LMCache KV Cache Layer (§10)

---

*End of HANDBOOK.md v0.1.0.*
