---
id: S0122
aliases: [S0122]
kind: theorem
title: rays in the span of two stabilizer states: 6, 6, 3 or 2 by stabilizer distance
status: refereed
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0120, S0121, S0205]
related: [S0110, S0105]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: [attacks/round28-amax/04-referee-r25-02.md, attacks/round36-referee/referee-N35.md]
superseded_by:
tags: [exact, rigid, overlap, rank-2]
statement_sha: aba94adc8a104bf8
---

## Statement

Let $s\not\propto t$ be stabilizer states, $V=\mathrm{span}(s,t)$, $k=k(s,t)$ ([[S0121]]). Then $|\Sigma(V)|=6$ if $k=0$ (Pauli pair) or if $k=1$ and $\langle s,t\rangle\ne0$; $|\Sigma(V)|=3$ if $k=2$ and $\langle s,t\rangle\ne0$; and $|\Sigma(V)|=2$ (so $V$ is rigid, [[S0120]]) in all other cases, i.e. iff $|\langle s,t\rangle|\le2^{-3/2}$ for normalised states and $t\not\propto Ps$ for every Pauli $P$.

## Description

Complete classification of rank-$2$ spans by number of stabilizer rays. The non-orthogonal cases are the overlap lemma of round 24 (05 Lemma 2.1, Clifford normal form $(|0^n\rangle,|+^k\rangle|0^{n-k}\rangle)$); the orthogonal cases use the normal form $(|0^{k+1}\rangle,|+^k\rangle|1\rangle)\otimes|0^{n-k-1}\rangle$, whose two-term combinations have support $\{0\}\sqcup(e_{k+1}+\langle e_1,\dots,e_k\rangle)$, a flat iff $k=0$. Consequence: the pairwise condition for rigidity is "overlap $\le2^{-3/2}$ **and** not a Pauli pair"; the overlap condition alone (05 Cor 2.2) misses the Pauli pairs. Combined with [[S0110]], a rigid rank-$2$ span has $a_{\max}\in\{0,1,2\}$ with all three values attained.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Thm 2.1, Cor 2.2, Prop 2.6.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Correct, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`: normal forms re-derived, the $d\ge3$ exclusion via $Q(e_1+e_2+e_3)$, orthogonal case via the three-point flat test; ray counts 6/6/3/2/2 re-enumerated in `scripts/r28_04_product_rays.py`).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N35.md`): Correct. Normal forms $(\lvert0^n\rangle,\lvert+^k\rangle\lvert0^{n-k}\rangle)$ and the orthogonal form rederived; ray counts 6, 6, 3, 2 and the overlap criterion all check. |
