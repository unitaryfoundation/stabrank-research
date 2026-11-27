---
id: S1906
aliases: [S1906]
kind: conjecture
title: Conj - graded multiplicativity - chi_R(varpi^e of a product of m quadric level sets of half-rank r) >= (c r)^(m - floor(e/2))
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0820, S0822]
related: [S0991, S0834, S1726, S0828, S1904, S1907, S0821]
proofs: []
referees: [attacks/round30-structure/21-referee-15.md]
superseded_by:
tags: [conjecture, integral-rank, tensor, multiplicativity, relaxed, round30]
statement_sha: 26c8221afdf61512
---

## Statement

There is a constant $c>0$ such that for all $m\ge1$, $r\ge2$, quadric level sets $Q_1,\dots,Q_m$ of half-rank $r$ on disjoint blocks of coordinates, and $0\le e\le2m$:
$$\chi_R\Big(\varpi^e\,\mathbf 1_{Q_1}\otimes\cdots\otimes\mathbf 1_{Q_m}\Big)\ \ge\ (cr)^{\,m-\lfloor e/2\rfloor}.$$

## Description

The depth-graded form of [[S0991]]. For $e\le1$ it follows from S0991 with $c=\frac12$ ([[S0821]](ii),(iii), $\rho_2(\mathbf 1_Q)\ge r$ from [[S0822]]). Consistent with every known construction: splitting $e=\sum_je_j$ over the factors, a factor costs $\le r+1$ at $e_j\in\{0,1\}$ (ladder; at $e_j=1$ it costs $\ge r/2$ by S0822) and $\le2$ at $e_j\ge2$; the conjecture says no non-product representation does better than the best splitting, up to $c^m$. Proved consequences (route file Prop 3.4, the atom-method paragraph of Section 3, Prop 4.1): (a) **the multiplicity form [[S1726]] can hold only with $C_0\ge2$** (towers with $r=2^m$ need $e\ge2m-4C-o(1)$ at dimension $(nM)^C$, while $\mu=2^m$), and [[S0828]] only with $C_0\ge1$; [[S1904]] shows $C_0=2$ is attained on towers; (b) any proof of S1726 that represents every atom indicator (the method of [[S1722]]) loses linearly in $\mu$: on $\mathrm{span}\{\mathbf 1,(-1)^{q_1},\dots,(-1)^{q_m}\}$ the atom indicators need exponent $\ge2m-O(C)$, although $L_V$ itself has exponent $0$ at dimension $O(nm)$; (c) on tower vectors S1726 implies that polynomial-size families containing a tower vector have multiplicity $2^{\Omega(m)}$ (Question [[S1907]]); conversely a yes to S1907 gives the vector form of S1726 at $t_m$ (take $V'=V+$ the tower span, exponent $2m$), but only with $C_0\ge2/c_a$, a constant depending on the size exponent $a$, so the two are equivalent only up to such constants. Not tested numerically beyond the $e=0$ data of S0991 ($m=2$).

## Evidence

`attacks/round30-structure/15-multiplicity-form.md` Section 3 (Conjecture 3.3, Propositions 3.4) and Section 4.

## History

- 2026-10-10 created in round 30 by route 15.
- 2026-10-10 checked by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Section 5): well posed; the $e\le1$ case from [[S0991]] with $c=\frac12$, consequences (a) and (b) re-derived (Props 3.4, the atom paragraph: $L_V=L_B+\sum_jR\mathbf 1_{\{q_j=1\}}$). Description (c) reworded: "equivalent" overstated the converse, which holds only with constants depending on $a$. No violating construction known; the first open case is $m=2$, $e=2$ ($\chi_R(2\cdot\mathbf 1_{Q_1\times Q_2})\ge cr$?), invisible to the mod-$\varpi^3$ shadow. Stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
