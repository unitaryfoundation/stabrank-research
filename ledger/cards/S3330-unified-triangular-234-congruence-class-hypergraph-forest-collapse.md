---
id: S3330
title: Unified Triangular 2-3-4 Congruence-Class Hypergraph Forest Collapse
kind: theorem
status: refuted
referees: []
priority: high
tags: [round32, unit-pivot, 234-hypergraph, forest-collapse, congruence-fusion, triangular-elimination]
uses: [S3085, S3323, S3324, S3328, S3928, S3664, S3667]
related: [S3331, S3335]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3670
statement_sha: 43141835a9f75e37
---

## Statement

Fix an integer shift level $e_{\mathrm{sh}} \ge 0$ and consider the deep shells $H_{\ge e_{\mathrm{sh}}+3} = \bigsqcup_{e=e_{\mathrm{sh}}+3}^{e_{\max}} H_{=e}$. Contract each shell $H_{=e}$ to its quotient set of shallow-congruence equivalence classes $\mathcal{V}_e := \mathrm{Cl}_{\mathrm{sh}}(H_{=e})$ (`S3089`), and let $\mathcal{V}_{\ge e_{\mathrm{sh}}+3} = \bigsqcup_{e \ge e_{\mathrm{sh}}+3} \mathcal{V}_e$. Let $\mathcal{E}_{234}$ be the collection of all realized deep hyperedges on $\mathcal{V}_{\ge e_{\mathrm{sh}}+3}$ of the following four types:
1. **3-Cell Hyperedges:** $(\mathcal{C}(l_1), \mathcal{C}(l_2); \mathcal{C}(l_3))$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 3$ (`S3089`);
2. **Type $(2+1+1)$ 4-Cell Hyperedges:** $(\mathcal{C}(l_1), \mathcal{C}(l_2); \mathcal{C}(l_3); \mathcal{C}(l_4))$ with $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 3$ (`S3323`, `S3324`);
3. **Type $(2+2)$ Coupled 4-Cell Hyperedges:** $(\mathcal{C}(l_1), \mathcal{C}(l_2); \mathcal{C}(l_3), \mathcal{C}(l_4))$ with $e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 3$ and $e_{\mathrm{eff}}(b_1, b_2) \ge e_{\mathrm{sh}} + 3$ (`S3328`);
4. **Type $(4)$ Coupled 4-Cell Hyperedges:** $(\mathcal{C}(l_1), \mathcal{C}(l_2), \mathcal{C}(l_3), \mathcal{C}(l_4))$ in a single shell $H_{=e}$ ($e \ge e_{\mathrm{sh}} + 3$) with $e_{\mathrm{eff}}(b_1, b_2) \ge e_{\mathrm{sh}} + 3$ (`S3328`).

Let $\mathcal{F}_{234} \subset \mathcal{E}_{234}$ be any maximal sub-hypergraph admitting a one-to-one pivot map $\pi: \mathcal{F}_{234} \hookrightarrow \mathcal{V}_{\ge e_{\mathrm{sh}}+3}$ such that $\pi(E) \in E$ is a distinct vertex of $E$ (with non-canceling unit coefficient in the shift equation of $E$) and ordering the hyperedges by the shell $e(\pi(E))$ (and within each shell by discovery order in a forest spanning tree) makes the incidence matrix strictly triangular. Then:

1. **Simultaneous Exact Vanishing:** There exists an explicit valuation-shift assignment $\{d_u\}_{u \in H_{\ge e_{\mathrm{sh}}+3}}$ with $d_u \in \varpi^{-e_{\mathrm{sh}}} R$ for all $u$ such that:
   - $\Delta_P(x) \equiv 0$ on **every** shallow-congruent 2-cell $P$ and **every** doubly coherent Type $(2+2)$ or Type $(4)$ slice (`S3328(1)`);
   - $\Delta_{E}(x) \equiv 0$ identically on **every** hyperedge $E \in \mathcal{F}_{234}$ (simultaneously across all $u_3 \in \mathcal{C}(l_3)$ of each 3-cell star `S3089` and all $u_4 \in \mathcal{C}(l_4)$ of each 4-cell fourth-piece star `S3323(3)`).
2. **Cyclomatic Excess Bound:** The number of non-forest hyperedge slices in $\mathcal{E}_{234} \setminus \mathcal{F}_{234}$ is bounded by the cyclomatic excess
   $$
   \beta_1(\mathcal{H}_{234}) := |\mathcal{E}_{234} \setminus \mathcal{F}_{234}| \ge |\mathcal{E}_{234}| - |\mathcal{V}_{\ge e_{\mathrm{sh}}+3}| + c_0(\mathcal{H}_{234}),
   $$
   and vanishes identically ($\beta_1(\mathcal{H}_{234}) = 0$) whenever $\mathcal{H}_{234}$ is a 2–3–4 hypergraph forest.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): $d_u\in\varpi^{-e_{\mathrm{sh}}}R$ inconsistent with root-deep shifts; hyperedges lack branch labels

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-04-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-04-report.md: literal text vacuous and intended reading false; S3670 states the intended theorem with branch-labelled edges and an explicit triangular condition.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3089 to S3928, S3664, S3667.
