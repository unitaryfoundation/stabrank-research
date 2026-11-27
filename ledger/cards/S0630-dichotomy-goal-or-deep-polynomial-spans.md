---
id: S0630
aliases: [S0630]
kind: theorem
title: dichotomy - either the goal holds or for all delta, eps > 0 infinitely many n carry a rank-attaining span of a 0/1 layer of dim < (4n)^(2+eps) with e_min >= n^(1-delta)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0585, S0620, S0629, S4180]
assumes: []
concludes: []
related: [S0023, S0627, S0631, S0632, S0426, S0311]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [exact, 2-adic, exchange, dichotomy, general-k]
lean:
statement_sha: 95565106f6ac1486
---

## Statement

At least one of the following holds.
1. [[S0023]]: there is $\epsilon>0$ with $\chi(T^{\otimes m})\ge m^{2+\epsilon}$ for all large $m$.
2. For every $\delta>0$ and every $\epsilon\in(0,\frac12]$, and every integer $k\ge3$ with $k>(2+\epsilon)/\delta$, there are infinitely many $n$ such that every rank-attaining span $V\subseteq\mathbb Q(i)^{2^n}$ of $t=\mathbf 1_{\Lambda_k}$ (these exist) satisfies $\dim V=\chi(t)<(4n)^{2+\epsilon}$ and $a_{\max}(V)\ge e^{\min}(V,t)\ge n^{1-\delta}$; hence $e^{\min}(t)\ge n^{1-\delta}$ and $A_{01}(\chi(t))\ge n^{1-\delta}$.

In particular, if 1 fails then $\limsup_M\log A_{01}(M)/\log M\ge\frac12$, and there are $n_j\to\infty$, $k_j$ and rank-attaining spans $V_j$ of $\mathbf 1_{\Lambda_{k_j}}$ on $n_j$ qubits with $\dim V_j\le n_j^{2+o(1)}$ and $e^{\min}(V_j,\mathbf 1_{\Lambda_{k_j}})\ge n_j^{1-o(1)}$.

## Description

Proof: if 1 fails, [[S0629]] gives infinitely many $n$ with $\chi(D^n_k)<(4n)^{2+\epsilon}$ at every layer; the layer depth inequality [[S0620]] then forces every span of $\mathbf 1_{\Lambda_k}$ of that dimension to have $e^{\min}>\frac2k(\frac{n^{1-(2+\epsilon)/k}}{4k}-k\log_2n-2)-3\ge\frac1{4k^2}n^{1-(2+\epsilon)/k}\ge n^{1-\delta}$ for large $n$ ($(2+\epsilon)/k<\min(1,\delta)$). Diagonalise over $\delta=\epsilon=1/j$ for the sequence; $\dim V_j\to\infty$ because $A_{01}(M)\le M\log_2M$. Quantifiers: branch 2 holds at infinitely many $n$, not all large $n$; the dimension is bounded above, the only lower bound being $\lceil(n-k+1)/2\rceil$ ([[S0311]]); the depth is $e^{\min}$ of a $0/1$ target over **all** rank-attaining spans, stronger than a statement about $a_{\max}$. The implication is one-way (branch 2 does not refute the goal). Qubit reading: polynomial-dimensional spans on $n$ qubits of nearly linear depth must exist unless the goal holds; every known span of depth $\approx n$ has dimension exponential in $n$ (sieve towers, $V_4^{\otimes m}$), every known polynomial-dimension example has depth $O(\log n)$. The sign chains of round 28 are the one candidate mechanism (round 29 routes 02, 03).

## Evidence

`attacks/round29-depth/01-general-k.md` §5, Theorem 5.1, Corollaries 5.2, 5.3.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §6: every quantifier of branch 2 checked, including that the $n$ of [[S0629]] depend on $\epsilon$ only and serve every admissible $k$; the diagonal sequence and the $\limsup$ clause re-derived; S0311 added to `related`). Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: only $e^{\min}\le a_{\max}$ and $A_{01}(M)\le M\log_2M$ are used; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
