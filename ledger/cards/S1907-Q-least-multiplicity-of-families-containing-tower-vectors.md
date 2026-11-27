---
id: S1907
aliases: [S1907]
kind: question
title: Q - least multiplicity of polynomial-size stabilizer families whose span contains a tower vector - is it 2^Omega(m)
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0100, S0822]
related: [S1726, S1906, S1904, S1723, S0991, S0134]
proofs: []
referees: [attacks/round30-structure/21-referee-15.md]
superseded_by:
tags: [question, multiplicity, tower, relaxed, round30]
statement_sha: d8b4f0bcd13fd045
---

## Statement

For $m\ge1$ let $t_m=\bigotimes_{j\le m}\mathbf 1_{\{q_j=1\}}$ on $\mathbb F_2^{2rm}$, $r=2^m$, $q_j=\sum_{s\le r}x^{(j)}_{2s-1}x^{(j)}_{2s}$, and let $\mu_*(t_m,K)$ be the least multiplicity $\max_x\#\{s\in B:x\in\mathrm{supp}\,s\}$ over sets $B$ of at most $K$ stabilizer states with $t_m\in\mathrm{span}B$. Is $\log_2\mu_*(t_m,2^{am})\ge c_am$ for every $a\ge1$, some $c_a>0$ and all large $m$?

## Description

The sharp test of the multiplicity form [[S1726]] (route file Prop 4.1). If the graded multiplicativity [[S1906]] holds: S1726 with constants $(C,C_0)$ implies $\log_2(2\mu_*(t_m,2^{am}))\ge(2m-2C(1+a)-1-o(1))/C_0$, i.e. a yes with $c_a$ close to $2/C_0$; and (still under S1906) a family with $|B|\le2^{am}$, $t_m\in\mathrm{span}B$ and $\log\mu_B=o(m)$ refutes S1726 for every $(C,C_0)$, while staying compatible with [[S0828]] (which allows depth $\ge2m$). Known: product families have $\mu_B\ge2^m$, since a block written with multiplicity $1$ is a disjoint union of flats inside $\{q_j=1\}$, of dimension $\le r$, hence needs $\ge2^{r-1}(1-o(1))$ states; the sieve-tower basis has $\mu=M=2^m$. Unconditional lower bound: essentially none, only $\mu_*\ge2$ for large $m$ (a multiplicity-$1$ family is a disjoint cover of $\mathrm{supp}\,t_m$ by flats of dimension $\le rm$, hence needs $\ge(2^{r-1}-\frac12)^m>2^{am}$ states); under [[S0991]], route 06's bound $\chi_R(t)\le K+((2n+5)(K+1))^\mu$ ([[S1723]](b)) and $\chi_R(t_m)\ge r^m$ give only $\mu_*(t_m,2^{am})\ge(1-o(1))\,m/(1+a)$. A non-product family of size $2^{O(m)}$ and multiplicity $2^{o(m)}$ containing $t_m$ is the counterexample candidate for S1726.

## Evidence

`attacks/round30-structure/15-multiplicity-form.md` Section 4.

## History

- 2026-10-10 created in round 30 by route 15.
- 2026-10-10 checked by round 30 route 21 (`attacks/round30-structure/21-referee-15.md` Sections 3, 5): well posed ($\mu_*\le2^m$ via the tower basis for $a\ge1$); Prop 4.1 arithmetic and the product-family remark re-derived. Description fixes: the S0991-conditional bound is $(1-o(1))m/(1+a)$, i.e. $m/(1+a)-O(\log m)$, not $m/(1+a)-o(1)$; added the unconditional $\mu_*\ge2$. Stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
