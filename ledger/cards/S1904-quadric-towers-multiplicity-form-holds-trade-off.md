---
id: S1904
aliases: [S1904]
kind: proposition
title: quadric towers satisfy the multiplicity form with C = 1, C0 = 2 at V' = V, and trade exponent 2 per factor for a factor r + O(1) of dimension
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0710, S0125, S0823, S1920, S1901]
related: [S1726, S0743, S0991, S1906, S0834, S0424]
proofs: [attacks/round30-structure/15-multiplicity-form.md]
referees: [attacks/round30-structure/21-referee-15.md]
superseded_by:
tags: [relaxed, enlargement, tower, multiplicity, round30]
statement_sha: a39a8c648aeb3328
---

## Statement

Let $V=\bigotimes_{j\le m}V_j$, $V_j=\mathrm{span}(\mathbf 1_{E_j},(-1)^{q_j}\mathbf 1_{E_j})$ on disjoint blocks, $q_j$ quadratic and non-constant on the flat $E_j$, $B$ the product basis ($M=2^m$, multiplicity $2^m$). Then $\varpi^{2m}L_V\subseteq L_B$, and for $0\le i\le m$ there is a stabilizer-spanned $V'_i\supseteq V$ with $\dim V'_i\le2^{m-i}\prod_{j\le i}(\lfloor\dim E_j/2\rfloor+4)$ and $\varpi^{2(m-i)}L_V\subseteq L_S(V'_i)$.

## Description

[[S1920]] on each factor and [[S1901]] give the first part; [[S0823]] ($L_{V_j}\subseteq L_S(V'_j)$, $\dim V'_j\le\lfloor\dim E_j/2\rfloor+4$) on $i$ factors gives the curve. For the sieve tower ([[S0125]]) the exponent $2m$ is attained. When every $q_j$ has half-rank $\ge2$, every stabilizer state of $V$ has full support (round 30 route 14), so $\mu(V)=M$ and [[S1726]] holds on towers with $C=1$, $C_0=2$, $V'=V$: the presented depth is already the logarithmic one. Conditional lower bounds (route file Props 3.2, 3.4): if [[S0991]] holds, exponent $\le1$ on the towers with $r=2^m$, $n=m2^{m+1}$ needs $\dim V'\ge\frac12r^m$, i.e. an enlargement constant $C\ge(\frac12-o(1))\log_2\mu(V)$; if the graded form [[S1906]] holds, exponent $e$ needs $\dim V'\ge(cr)^{m-\lfloor e/2\rfloor}$, so S1726 can hold only with $C_0\ge2$ and the curve above is sharp up to constants per factor. Compare [[S0424]] (single-flat Fourier granularity, the same $2\log_2$ for sparse character families).

## Evidence

`attacks/round30-structure/15-multiplicity-form.md` Section 3; exponent of $L_V/L_B$ checked exactly for one and two sieve pairs on $4$-bit blocks ($2$ and $4$): `uv run --with numpy python scripts/r30_15_fam.py tower 2`.

## History

- 2026-10-10 created in round 30 by route 15.
- 2026-10-10 refereed Correct by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Sections 3, 4): [[S1900]] per factor (any non-constant $q_j$), [[S1901]] with $L_{\otimes B_j}=\otimes L_{B_j}$, and the curve from [[S0823]] on $i$ factors re-derived; the conditional bounds in the Description (route Props 3.2, 3.4) re-derived, including the arithmetic $C\ge(m^2-1)/(2m+1+\log_2m)$ and $e\ge2m-4C-o(1)$; the "$C=1,C_0=2$" reading needs $\mu(V)=M$ (half-rank $\ge2$, route 14) and is so qualified. Independent check `uv run --with numpy python scripts/r30_21_cell.py tower 2`: exponent $4$, $L_V/L_B\cong R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$. Status set to refereed.
- 2026-10-12 coordinator (ledger review): S1900 (route 15's multiplicity-2 lemma) dropped before the merge as a duplicate. Its statement $\varpi^2L_V\subseteq L_B$ for a basis $B$ of multiplicity $\le2$ is [[S1920]] applied to the coordinates in $B$ of each integral vector of $V$ (the referee route 21 noted S1900 is S1920's whole-basis case); `uses` and links re-pointed to S1920.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
