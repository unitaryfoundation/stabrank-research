---
id: S34738
aliases: [S34738]
kind: question
title: star problem - must any family of affine flats of odd vectors avoiding weight 3, whose points of weight 3 mod 4 partition the weights 7, 11, 15, ..., have at least c n^(1+delta) (conjecturally c n^3) members?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: []
assumes: []
concludes: []
related: [S34734, S34735, S34736, S34737, S34557, S0351, S34671, S0064]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, flats, open]
lean:
statement_sha: 326a9520eba1f243
---

## Statement

For $n\ge7$ let $P(n)$ be the least number of affine subspaces $F_1,\dots,F_P$ of $\mathbb F_2^n$, each consisting of odd-weight vectors and containing no vector of weight $3$, such that every $x$ with $|x|\equiv3\pmod4$ and $|x|\ge7$ lies in exactly one $F_j$. Are there $c,\delta>0$ with $P(n)\ge cn^{1+\delta}$ for all large $n$? (Is $P(n)\ge cn^3$?)

## Description

The smallest concrete open statement of line 68.

Known bounds ([[S34734]]): $n-6\le P(n)\le\binom{n-3}4$. The upper bound is attained by the cells "first four ones". The lower bound comes from the polynomial method on one triple face, and one flat can serve every face.

Meaning. Every admissible family gives the E-simple $M$-decomposition $\mathbf 1_{\rm Odd}-\sum_j\mathbf 1_{F_j}$ of $\delta_{n,3}$, so $\chi(D^n_3)\le2P(n)+2$.
- $P(n)=o(n^3)$ would refute the cubic conjecture [[S0351]] and beat the best known construction [[S0064]].
- [[S0351]] implies $P(n)=\Omega(n^3)$.
- A positive answer is the E-simple question [[S34557]] restricted to stars (one term carrying all triples), and it follows from LG$(2)$ ([[S34736]], [[S34737]]).

Reformulation ([[S34735]]): count the least number of labelings $\ell_j:[n]\to\mathbb F_2^{c_j}$ whose nonzero values form a sum-free set (with the exceptional zero-label case) such that every such $x$ has zero label sum under exactly one $\ell_j$.

[[S34671]] shows one flat can contain a constant fraction ($\approx5.4\%$) of all weight-7 points, so counting the weight-7 layer alone cannot give more than a constant. The difficulty is exactness of the partition across all weights $7,11,\dots$ at once.

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Sections 1.5 (iii) and 2.

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
