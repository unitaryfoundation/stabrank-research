---
id: S2957
aliases: [S2957]
slug: spanning-tree-codimension-drop-exclusion-of-low-m-cells
kind: theorem
title: Spanning-tree codimension drop and pairwise-disjoint Kraft cap excluding low-dimension m-cells
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2940, S2944, S3840, S4061]
assumes: []
concludes: []
related: [S2108, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: [attacks/round35-repair/referee-R09.md]
tags: [spanning-tree, codimension-drop, branching-cap, pairwise-disjoint-punctures, general-m, round31, wave3]
statement_sha: 02635f48fab291a0
---

## Statement

Let $3 \le m \le 8$ and $T \in \binom{H_{\mathrm{deep}}}{m}$ be a realized deep $m$-cell off $U_{\le T_*}$.

1. (**Spanning-tree codimension drop criterion for zero-cost high-$m$-cell pruning**) If $T$ admits a spanning tree $\mathcal{T}$ rooted at $l_1 \in T$ whose edges $(u, v) \in E(\mathcal{T})$ have pairwise relative codimension $\mathrm{codim}_{A_u}(A_u \cap A_v) \le c_*$, then by `S2345`(2), $\dim A_T \ge \dim A_{l_1} - (m-1)c_*$. Whenever $\Omega_{T,a}^\circ$ has codimension $\le c_{\mathrm{hull}}$ in $A_{T,a}$ and $\dim A_{l_1} > T_*(\mu_0) + (m-1)c_* + r_{\lambda,\mathrm{rel}}(T) + c_{\mathrm{hull}}$, we have $\dim F_*(T,a) > T_*(\mu_0)$, placing $(T,a)$ in the zero-cost pruned high-cell family $\mathcal{H}_m$ of `S2942`.

2. (**Bounded branching factor $< 2^{c_*}$ from $(m-1)$-cells to $m$-cells in the Overlap-$m$-Clean regime**) Suppose $T_{m-1} \in \binom{H_{\mathrm{deep}}}{m-1}$ is a realized $(m-1)$-cell whose affine hull $F_*(T_{m-1})$ satisfies $F_*(T_{m-1}) \cap \mathrm{Ov}_{m+1}(H_{\mathrm{deep}}) = \emptyset$. By `S2944`(3), all non-empty $m$-cell punctures $P^*_l := F_*(T_{m-1}) \cap A_l$ ($l \in H_{\mathrm{deep}} \setminus T_{m-1}$) are pairwise disjoint in $F_*(T_{m-1})$ with codimension $c^*_l \ge 2$ and Kraft sum $< 1$. Therefore, for every cutoff $c_* \ge 2$, $F_*(T_{m-1})$ can intersect at most $2^{c_*} - 1$ pieces $l \in H_{\mathrm{deep}} \setminus T_{m-1}$ of codimension $c^*_l \le c_*$ (and at most $3$ of codimension $2$), capping the low-codimension branching factor from $(m-1)$-cells to $m$-cells by $< 2^{c_*}$ independently of $M$. In particular, at $m = 4$: across all Overlap-4-Clean 3-cell hulls $F_*(T_3)$ ($F_*(T_3) \cap \mathrm{Ov}_5(H_{\mathrm{deep}}) = \emptyset$), each $F_*(T_3)$ spawns at most $3$ codimension-2 four-cell children, collapsing the $\binom{M}{4}$ fourth-piece factor $M - 3$ down to $\le 3$.

## Description

Combines the spanning-tree codimension drop inequality `S2345`(2) with the general-$m$ Multiplicity-Kraft disjointness rule `S2944`(3) to bound the creation of low-dimension $m$-cells in two complementary ways: small pairwise codimension drops keep $\dim F_*(T,a) > T_*(\mu_0)$ in the zero-cost pruned regime of `S2942`, while in the Overlap-$m$-Clean regime each $(m-1)$-cell hull can branch into at most $3$ codimension-2 (and $< 2^{c_*}$ codimension-$\le c_*$) $m$-cells.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 7, Theorem 7.4).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R09.md`): Minor. Clause 1 is `S2345`(2) plus fibre dimension, reading $r_{\lambda,\mathrm{rel}}(T)$ as $\mathrm{rank}\,\Lambda_T^{\mathrm{rel}}$; clause 2 is `S2944`(3) at $m-1$. Both re-derived. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: comes through S2944(3) and S2345(2).
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; clause 2 comes through S2944(3), clause 1 through S2345(2) (R09).
- 2026-10-30 attacks/round35-repair/W3-D-report.md: clause 1 cites S2345(2) by name, which stands and is S4061.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
