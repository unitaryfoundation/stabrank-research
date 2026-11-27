---
id: S4194
aliases: [S4194]
kind: theorem
title: three real quadratic phases on one flat, rigid iff pairwise rigid, and every full-support ray lies in a pair span
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0120, S0122, S0136, S4181]
assumes: []
concludes: []
related: [S0130, S0127, S0135]
proofs: [attacks/round25-exchange/02-rigid-spans.md, attacks/round36-referee/referee-N39.md]
referees: [attacks/round37-referee/referee-R34.md]
superseded_by:
tags: [exact, rigid, rank-3, single-flat, round36]
lean:
statement_sha: 98be5d6120f33f88
---

## Statement

Let $s_1=\mathbf 1_A$, $s_2=(-1)^{q_2}\mathbf 1_A$, $s_3=(-1)^{q_3}\mathbf 1_A$ be independent with $q_2,q_3$ quadratic on the flat $A$, and $C_{\epsilon\eta}=\{x\in A:q_2(x)=\epsilon,\ q_3(x)=\eta\}$.

1. If all four cells are nonempty, then $V=\mathrm{span}(s_1,s_2,s_3)$ is rigid iff its three pairs are rigid, i.e. iff none of $q_2,q_3,q_2+q_3$ or their complements is affine or a product of two affine functions. Every stabilizer state $\sum_jc_js_j$ of support $A$ has some $c_j=0$, so it lies in a pair span. If none of $q_2,q_3,q_2+q_3$ is affine, the only stabilizer rays of $V$ with support $A$ are $s_1,s_2,s_3$.
2. If a cell is empty, exactly three are nonempty, $V$ is the space of all cell-constant functions on $A$, and $V$ is rigid iff the only cell-constant stabilizer states are $s_1,s_2,s_3$.

## Description

Successor of [[S0130]], refuted by referee N39. The sealed "in particular no fourth full-support stabilizer state, real or $\mathbb Z_4$-twisted, lies in the span of three real phases with nonempty cells" is false: on $\mathbb F_2^2$, with $q_2=x_1$, $q_3=x_2$, $i^{x_1}=\frac{1+i}2s_1+\frac{1-i}2s_2$. With degree exactly $2$: on $\mathbb F_2^3$, $q_2=x_1x_2+x_3$, $q_3=q_2+x_1$, all four cells are nonempty and $(-1)^{q_2}i^{x_1}=\frac{1+i}2s_2+\frac{1-i}2s_3$. The proof only shows that a support-$A$ ray has some $c_j=0$; it treated "full ray" (all $c_j\ne0$) as "full-support". The iff and clause 2 stand.

Proof of the new clause. Values on cells satisfy $v_{00}+v_{11}=v_{01}+v_{10}$, and $2c_1=v_{00}+v_{11}$. Values in $r\mu_4$ with $v_{00}=r$, $v_{11}=r\alpha$: if $c_1\ne0$ then $\alpha\ne-1$, and $1+\alpha=\beta+\gamma$ forces $c_2=0$ or $c_3=0$ (route 02, Theorem 2.5). A pair combination $a+b(-1)^q$ of support $A$ with $ab\ne0$ has value ratio $\pm i$, so it is $\propto i^{\pm q}$; this is a Clifford phase only if $q$ is affine.

Gap repaired in the iff, from N39: if the single zero cell $C$ has $A\setminus C=F$ of codimension at least $2$, then $q_2+\epsilon$, $q_3+\eta$ have degree at most $2$ and vanish off $F$, so each is $0$ or $\mathbf 1_F$, which leaves at most two cells. So $C$ is a hyperplane, as the route needs.

Route 02's Theorem 2.5(2) adds a false sentence on cell-constant $\mu_4$-phases, not sealed in S0130 and not sealed here.

## Evidence

- `attacks/round25-exchange/02-rigid-spans.md`, Theorem 2.5, Remark 2.3.
- `attacks/round36-referee/referee-N39.md`, S0130.

## History

- 2026-10-30 created in round 36 by agent Y3 as the successor of S0130.
- 2026-10-30 Created by Y3 as the successor of S0130. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R34.md`): Correct. Cell values, the hyperplane repair, the pair-span classification via S4181, and clause 2 by dimension count were all re-derived; the corrected support-$A$ clauses hold. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
