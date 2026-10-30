---
id: S3062
slug: cross-shell-spanning-forest-exchange-3cell-discrepancy-vanishing
title: Cross-Shell Spanning-Forest Collapse via Exchange 3-Cell Discrepancy Vanishing
kind: theorem
status: deprecated
priority: high
tags: [dicke-state, magic-kernel, round31-argon, spanning-forest, exchange-3cell, cross-shell-collapse]
uses: [S0001, S0065, S0420, S0425, S2340, S2341, S2342, S2344, S2345, S2621, S2622, S2863, S2865, S3060, S3061]
related: [S0023, S2346, S2802]
proofs: [attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3901
statement_sha: 9d629b77b4a023b3
---

## Statement

Fix odd $k \in \{3, 5, 7\}$. In the 2-cell pure-locus adjacency graph $\mathcal{G}_2(k)$ (`S2621`) and the cross-shell spanning-forest coefficient system (`S2622`), suppose an edge $e = \{1, 2\} \in E(\mathcal{G}_2(k))$ or a cross-shell transition between components of shell $d$ and shell $d'$ is mediated by an exchange 3-cell $A_{123} = A_1 \cap A_2 \cap A_3$ satisfying $\dim(A_{123}) \ge \dim(A_{12}) - 2$ and $\mathrm{rank}(\Omega|_{W_{123}}) \ge 2(m-1) \ge 2$. Then:

1. (**Exact Vanishing of the Exchange 3-Cell Discrepancy**) In the `S2622` spanning-forest coefficient formula along a path $P = (v_0, v_1, \dots, v_\ell)$,
   $$\tilde{c}_{v_\ell} = (-1)^\ell \tilde{c}_{v_0} + \sum_{s=1}^{\ell} (-1)^{\ell-s} \left(\binom{n}{k}^{-1/2} - \Delta_{e_s}\right),$$
   the 3-cell discrepancy $\Delta_{e_s}$ emitted by any pure exchange 3-cell $A_{v_{s-1} v_s m}$ meeting the symplectic rank threshold vanishes identically ($\Delta_{e_s} = 0$), because `S3060` locks $\tilde{c}_m = 0$ (eliminating pure 3-cell leakage) and `S3061` locks sibling 3-cell coefficients to exact equality across parallel hyperplane slices.

2. (**Cross-Shell Spanning-Forest Component Collapse**) Any connected component $\mathcal{C} \subseteq \mathcal{G}_2(k) \cup \mathcal{G}_3^{\mathrm{symp}}(k)$ joined by pure 2-cell edges and symplectic-rank-preserving pure 3-cell exchanges collapses to a **single scalar degree of freedom** $\lambda_{\mathcal{C}} \in \mathbb{C}$: for every state $a \in \mathcal{C}$ of support dimension $d_a$,
   $$c_a \, 2^{-d_a/2} \varepsilon_a \in \left\{\lambda_{\mathcal{C}}, \, \binom{n}{k}^{-1/2} - \lambda_{\mathcal{C}}\right\},$$
   merging the shell-$d$ and shell-$d'$ components whenever a pure exchange 3-cell of codimension $\le 2$ bridges them.

## Proof

See Section 2 (Theorem 2.2) of `attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md`.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Overclaimed. $\mathcal G_2(k)$, $\Delta_e$, path formula absent from S2621, S2622 and route; route Thm 2.2 is 2-adic on $\mathcal G_{2,3}$. Rests on S3060, S3061; two-value collapse ignores point-dependent phases.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Overclaimed; holonomy survives, proved directly in S3901; undirected forest bullet false by E1, rooted form S3902.
