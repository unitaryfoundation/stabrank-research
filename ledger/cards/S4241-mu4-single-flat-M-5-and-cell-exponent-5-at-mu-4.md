---
id: S4241
aliases: [S4241]
kind: theorem
title: Exact resolution of mu_4 single-flat M = 5 - a_max <= 4 - and the cell-closure basis exponent at mu <= 5, with 5 at mu = 4
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0100, S0420, S0710, S2100, S2101, S2160]
assumes: []
concludes: []
related: [S2161, S0131, S0500, S1908, S2107, S2220, S4243]
proofs: [attacks/round30-structure/25-single-flat-thin-cells.md, attacks/round30-structure/22-cell-closure.md, attacks/round36-referee/referee-N48.md]
referees: [attacks/round36-referee/referee-N115.md]
superseded_by:
tags: [single-flat, mu-4, M-5, S0131, S1908, cell-closure, log-depth, successor]
lean:
statement_sha: fa89ce3586798823
---

## Statement

For every $5$-dimensional single-flat stabilizer family $B=\{g_l=\tau_l\mathbf 1_A\}_{l=1}^5$ on an affine flat $A\cong\mathbb F_2^d$ in any number of qubits $n$, with span $V=\mathrm{span}_K(B)$:
$$a_{\max}(V)\le4<2\log_25,\qquad\text{and}\qquad e_B(V)=\epsilon(P)\le6=2\lceil\log_25\rceil.$$
Consequently, let $f(\mu)=2\lceil\log_2\mu\rceil$ for $\mu\in\{1,2,3,5\}$ and $f(4)=5$. For every finite family $B=\{\tau_l\mathbf 1_{A_l}\}_{l=1}^M$ of unit-entry stabilizer states of overlap multiplicity $\mu_B\le5$ and its cell closure $B^{\rm cell}=\{\tau_l\mathbf 1_{A_T}:\emptyset\ne T\subseteq[M],\ l\in T,\ A_T\ne\emptyset\}$,
$$\varpi^{f(\mu_B)}L_V\subseteq L_{B^{\rm cell}}\subseteq L_S(V^{\rm cell}),\qquad\text{so}\qquad r(V,V^{\rm cell})\le e(V,B^{\rm cell})\le6\quad\text{at }\mu_B=5,$$
and at $\mu_B=4$ moreover $\varpi^4L_V\subseteq L_S(V^{\rm cell})$.

## Description

Successor of [[S2161]], refuted by referee N48.

What was wrong. The sealed Consequence reads $\varpi^{2\lceil\log_2\mu_B\rceil}L_V\subseteq L_{B^{\rm cell}}$, which at $\mu_B=4$ is $\varpi^4$. Route 25 Theorem 1.4(3) writes the claim for $\mu\le5$ but checks only $\mu=5$. Counterexample on $\mathbb F_2^2$: $g_1=1$, $g_2=i^x(-1)^y$, $g_3=(-i)^x(-1)^y$, $g_4=(-1)^x(-i)^y$. Here $B^{\rm cell}=B$, $L_V=R^4$, and $\mathbf 1_{(0,0)}=\frac14g_1+\frac{3-i}8g_2+\frac{1-i}8g_3+\frac{1+i}4g_4$ has a coefficient of valuation $-5$. This is one of the $48$ sets of [[S0425]], and [[S2100]]'s Description already gives $5$ there.

What changed. The exponent at $\mu_B=4$ is $5$ in $L_{B^{\rm cell}}$. The form with $\varpi^4$ holds in $L_S(V^{\rm cell})$. The first display and the case $\mu_B=5$ are the root's, verbatim, and they are what every user needs.

Proof. First display: route 25 Lemma 1.3, Theorem 1.4, Lemma 1.6, Theorem 1.5, Theorem 1.7, with [[S2160]]. N48 read the scripts, and the outputs are quoted, not re-run. Two readings: in Theorem 1.7 "contradicting minimality" should be: directly $\varpi^mc_z\in L_S(V)$ with $m\le4$, so $\varpi^4t\in L_S(V)$; and the branch "$a_{\max}\le3$ on 3 qubits", cited to S0500, which does not state it, is carried by `scripts/r30_28_check_M5_30.py`. Consequence: [[S2100]](i),(ii) with $s(2)=2$, $s(3)\le3$, $s(4)=5$ on cells of rank at most $4$, and the first display on flat cells of rank $5$; a non-flat cell has $|T|\le\mu_B-1$ ([[S2101]]). The last clause is [[S2101]](iii).

## Evidence

- `attacks/round30-structure/25-single-flat-thin-cells.md`, Lemma 1.3, Theorem 1.4, Theorem 1.7.
- `attacks/round30-structure/22-cell-closure.md`, Theorem 1.2, Corollary 1.5, Theorem 1.6, Corollary 1.7.
- Scripts: `scripts/r30_25_mu4_M5.py`, `scripts/r30_25_univ_M5.py`, `scripts/r30_25_inspect_e5_and_M7.py`, `scripts/r30_28_check_M5_30.py`.
- `attacks/round36-referee/referee-N48.md`, family $G$ and the notes on S2161.

## History

- 2026-10-31 created in round 36 by agent Y8 as successor of S2161.
- 2026-10-31 Created as successor of S2161: first display and $\mu_B=5$ verbatim, exponent 5 in $L_{B^{\rm cell}}$ at $\mu_B=4$; attacks/round36-referee/Y8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N115.md`): Correct. Dual reduction, Lemma 1.6, $\beta$ argument and scripts sound; Consequence re-derived at each $\mu_B$. Computation outputs quoted, not re-run. |
- 2026-10-31 Coordinator reran the four `scripts/r30_25_*` and `scripts/r30_28_check_M5_30.py` checks: 30 survivors at $e=5$, and across them 966 rank-5 subsets with maximum exponent 2, 150 realisable with maximum 0. Results are in `attacks/round36-referee/README.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
