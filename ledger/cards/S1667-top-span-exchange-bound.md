---
id: S1667
aliases: [S1667]
kind: lemma
title: top-span exchange - e_min(V,t) <= a_max(V_W) for the span V_W of the negative pieces of any decomposition in V; with S0620 a layer bound
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S0100, S0101, S0164, S0620, S4180]
related: [S0169, S0175, S1668]
proofs: [attacks/round30-structure/03-symmetry-classes.md]
referees: [attacks/round30-structure/12-referee-03.md, attacks/round36-referee/referee-N86.md]
superseded_by:
tags: [exact, 2-adic, exchange, Dicke]
statement_sha: 2e2aed9dbfe62890
---

## Statement

Let $t$ be integral, $t=\sum_{l\le M}b_ls_l$ any exact decomposition, $V$ the span of its pieces, $W=\{l:v(b_l)<0\}$ and $V_W$ the span of $\{s_l:l\in W\}$. Then
$$e^{\min}(V,t)\le a_{\max}(V_W)\le\dim V_W\log_2\dim V_W$$
(both $0$ if $W=\emptyset$). For $t=\mathbf 1_{\Lambda_k}$ with $k\ge2$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$: $N\le\dim V\cdot D_k\big(a_N-1+\lceil\frac k2(3+a_{\max}(V_W))\rceil\big)$.

## Description

$h=\sum_{l\notin W}b_ls_l\in L_S(V)$ and $t-h=\sum_Wb_ls_l$ (the top carry of [[S0164]]) is integral and lies in $V_W$, so $\varpi^at$ with $a=a_{\max}(V_W)$ lies in $L_S(V)$; [[S0101]] gives the first inequality, [[S0103]] the second, [[S0620]] the layer bound. No rank-attainment is used. Reading: depth can only be as large as the lattice exponent of the span of the negative pieces, so a cheap decomposition needs a top span of dimension $d$ with $d\log_2d\gtrsim\frac2{k^2}nM^{-1/k}$. Its use is that symmetry bounds $\dim V_W$ without bounding the number of negative pieces ([[S1668]]).

## Evidence

Route file Lemma 4.1.

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 refereed by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 6): $h\in L_S(V)$, $c=t-h\in L_{V_W}$, $L_S(V_W)\subseteq L_S(V)$, [[S0101]], [[S0103]] on $V_W$, [[S0620]] re-checked. Correct after a Statement fix made before the first build: old "For $t=\mathbf 1_{\Lambda_k}$, $N=\binom nk$," new "For $t=\mathbf 1_{\Lambda_k}$ with $k\ge2$, $N=\binom nk$," ([[S0620]] is proved for $k\ge2$). Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only $a_{\max}(V)\le M\log_2M$ is used; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N86.md`): Correct. $h\in L_S(V)$, $c=t-h\in L_{V_W}$, $\varpi^{a}c\in L_S(V_W)\subseteq L_S(V)$, then S0101, S4180, and S0620 with $D_k$ nondecreasing. No rank-attainment or independence of pieces is used. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
