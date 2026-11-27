---
id: S0355
aliases: [S0355]
kind: theorem
title: a positive answer to S0336 (c-separability of optimal decompositions) gives c*_2 > 0
status: refereed
priority: archived
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309, S0320, S0337]
assumes: [S0336]
concludes: [S0338]
related: [S0339, S0356]
proofs: [attacks/dicke-program/proofs/quadratic_weight2.tex, writeup/series/06_second_layer.tex]
referees: [attacks/round37-referee/referee-R24.md]
superseded_by:
tags: [W-state, Dicke, layer-constant, reduction]
statement_sha: 361415cc7b8a5325
---

## Statement

If there are $c>0$ and $a_0\ge1$ such that every optimal decomposition of $\psi_{a,b}$ with $a,b\ge a_0$ is $c$-separable (a positive answer to [[S0336]]), then $\chi(D^{2m}_2)\ge\gamma(m,m)\ge\frac c2m^2-ca_0m$ for every $m\ge1$, hence $c^*_2>0$ ([[S0338]]).

## Description

Reduction card. Proof: the one-step reduction [[S0337]] gives $\gamma(m,m)\ge\frac c2m^2-ca_0m$ under exactly this hypothesis, and the bipartite restriction of [[S0320]] with $|A|=|B|=m$ gives $\chi(D^{2m}_2)\ge\gamma(m,m)$; so $\chi(D^{2m}_2)/\binom{2m}2\ge c/4-o(1)$ and the limit $c^*_2$ ([[S0309]]) is at least $c/4$. The reduction [[S0337]] is from a private note and unrefereed, and this card inherits that.

## Evidence

`attacks/dicke-program/proofs/quadratic_weight2.tex` (one-step reduction), `writeup/series/06_second_layer.tex` (Proposition 3, Theorem 4).

## History

- 2026-10-03 card created; combination of S0337 and S0320.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R24.md`): Correct. S0337 plus bipartite restriction (S0320) plus limit (S0309). The private step S0337 is reproved below in six lines from the Pauli projection and two coordinate restrictions. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
