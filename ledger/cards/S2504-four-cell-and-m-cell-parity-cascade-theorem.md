---
id: S2504
aliases: [S2504]
kind: proposition
title: "4-cell and m-cell residue-parity cascade under constant-ratio pair collapse"
status: refuted
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S2100, S2120, S2500, S2501, S2502]
assumes: []
concludes: []
related: [S0925, S2503]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: []
superseded_by: S3810
tags: [four-way-cell, m-way-cell, parity-cascade, pair-collapse, residue-parity, round31]
statement_sha: 03fdff52cad0e9ed
---

## Statement

Let $t = \sum_{l=1}^M c_l s_l \in R^{2^n}$ and let $\Omega_T \ne \emptyset$ ($T \in \mathcal{T}$) be a realised cell with $e_T = \max_{l \in T}(-v_\varpi(c_l)) \ge 1$.

1. **(4-Cell Parity Dichotomy, $|T| = 4$):** Order $T = \{i, j, k, m\}$ with $e_i \ge e_j \ge e_k \ge e_m$. Then either:
   - **(1a) 4-way top tie ($|T_{\max}| = 4$):** $e_i = e_j = e_k = e_m = e_T$; or
   - **(1b) 2-way top tie ($|T_{\max}| = 2$):** $e_i = e_j = e_T > e_k \ge e_m$. If in addition $e_i \ge \max(e_k, 0) + 3$, then $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ is constant on $\Omega_T$, and the effective 3-cell $\widetilde{T} = \{p_{ij}, k, m\}$ with $\tilde{e}_{ij} := -v_\varpi(c_i\zeta_{ij} + c_j)$ satisfies: whenever $\max(\tilde{e}_{ij}, e_k) \ge 1$, **exactly two** of $\{\tilde{e}_{ij}, e_k, e_m\}$ tie for the maximum $\max(\tilde{e}_{ij}, e_k)$ (so either $\tilde{e}_{ij} = e_k > e_m$ or $e_k = e_m > \tilde{e}_{ij}$).
2. **(General $m$-Cell Layer Parity Cascade):** If $T = L_1 \sqcup L_2 \sqcup \dots \sqcup L_s$ is partitioned into depth layers $e(L_1) > e(L_2) > \dots > e(L_s) \ge 1$ with consecutive gaps $e(L_r) - e(L_{r+1}) \ge 3$ such that each layer $L_r$ cancels below $e(L_{r+1})$ via constant-ratio pairs on $\Omega_T$, then every layer $L_r$ has even cardinality $|L_r| \in 2\mathbb{Z}_{\ge 1}$.

## Description

Proposition 2.4 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Applies `S2500` and `S2501` to 4-cells and general $m$-cells: on a 4-cell, if the top two pieces $\{i, j\}$ have a gap $\ge 3$ above $\{k, m\}$, they collapse on $\Omega_T$ to a single effective piece $\tilde{c}_{ij}$, reducing the 4-cell to an effective 3-cell where the second-level parity law forces either $\tilde{e}_{ij} = e_k > e_m$ or $e_k = e_m > \tilde{e}_{ij}$.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §2.3 (Proposition 2.4).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R04.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R04.md`): Wrong. Clause 1 holds. Clause 2: a lower layer can tie with an earlier layer's residual. Five pieces, depths $7,7,4,4,1$, $t=0$: $|L_3|=1$. If $L_s$ is also paired the clause is a tautology. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: clause 2 false, no use, repair is a tautology, so no successor; clause 1 is true, S3810.
