---
id: S3841
aliases: [S3841]
kind: theorem
title: Reed-Muller degree 2(rho-1) of phase-sum predicates on subflats of a relative affine-phase flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2620, S2940]
assumes: []
concludes: []
related: [S2945, S2946, S2958, S3629]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md#thm-42]
referees: [attacks/round36-referee/referee-N45.md]
superseded_by:
tags: [reed-muller, degree-collapse, parity-hull, successor]
lean:
statement_sha: e44de35eec17798a
---

## Statement

Let $T$ be a set of $m\ge2$ pieces with $A_T\ne\emptyset$, $a\in W_T$, and let $F\subseteq A_{T,a}$ be a non-empty affine subflat of the relative affine-phase flat of `S2940`. Let $g_T(x):=\sum_{l\in T}c_l\tau_l(x)$ with $c_l\in\mathbb C$, and $\rho_T(F):=\dim_{\mathbb C}\mathrm{span}\{\tau_l|_F:l\in T\}$. Then for every $\mu_4$-invariant $\mathcal S\subseteq\mathbb C$, the indicator of $\{x\in F:g_T(x)\in\mathcal S\}$ is an $\mathbb F_2$-polynomial on $F$ of degree at most $2(\rho_T(F)-1)\le2(m-1)$. In particular, if it is not identically zero, its support has at least $2^{\dim F-2(\rho_T(F)-1)}$ points.

## Description

Clause 1 of S2945, which R08 confirmed. On $F\subseteq A_{T,a}$ every $\lambda_l-\lambda_{l_1}$ is constant mod 2, so $r_{\lambda,\mathrm{rel}}$ vanishes on $F$, and `S2620`(1), last parenthesis, gives the degree; (3) gives the support bound. If $r$ disjoint pairs of $T$ have proportional phases on $F$, then $\rho_T(F)\le m-r$, and the bound reads $2(m-r-1)$.

Dropped from the root: clause 2, false at $k=3$ (R08: three antidiagonal pairs give $W\subset\Lambda_3$ with $g\equiv1$ although $2^{3}>4$), because it used the formula $\sum_j\binom k{2j}\binom{d_0-k+j}j$, which is no slice bound. Also dropped: the parenthetical "as holds in S2344(3), S2683(3b)", which gives proportionality on the cell and not on its hull.

The correct form of clause 2 is one line and has no user, so it gets no card: on an unpunctured $W\subseteq(C_T^H\setminus U_{\le T_*})\cap A_{T,a}$, $\ 2^{d_0-2(\rho_T(W)-1)}>\sum_{j\le k}\binom{d_0}j$ implies $W\cap\Lambda_k=\emptyset$ and $g\equiv0$ on $W$. At $m=4$ this gives $d_0\ge16,13,10$ at $k=3$, $d_0\ge21,18,14$ at $k=5$, and $d_0\ge26,23,18$ at $k=7$ for $\deg\le6,4,2$. Those numbers are recomputed in `attacks/round35-repair/W2-D-report.md`.

## Evidence

Route 33 Theorem 4.2(1); `attacks/round35-repair/referee-R08.md`, section S2945.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 1 of S2945.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N45.md`): Correct. On $A_{T,a}$ relative phases are signs of degree $\le2$, so $r_{\lambda,\mathrm{rel}}=0$; S2620(1),(3) on $F$ give the degree and support bounds. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
