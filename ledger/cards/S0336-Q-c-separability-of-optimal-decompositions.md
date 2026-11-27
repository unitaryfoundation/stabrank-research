---
id: S0336
aliases: [S0336]
kind: question
title: is there c > 0 such that every optimal decomposition of psi_{a,b}, for all large a and b, is c-separable? (quadratic at weight 2)
status: stated
priority: parked
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0337]
related: [S0338, S0339, S0045, S0057]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound]
statement_sha: d70d3efbb556cb9e
---

## Statement

Is there $c>0$ such that every optimal decomposition of $\psi_{a,b}=W_a\otimes W_b$, for all sufficiently large $a$ and $b$, is $c$-separable in the sense of [[S0337]]? A positive answer gives $\gamma(m,m)\ge(c/2)m^2-O(m)$, hence $c^{**}>0$ and $c^*>0$ (quadratic rank at the second Dicke layer).

## Description

`proofs/quadratic_weight2.tex`, Problem (open). Data (Note 6i, Remark 8, over the complete lists [[S0325]]): every optimal decomposition at $(3,3)$, $(3,4)$, $(4,4)$ is $\frac13$-separable, with $1/3$ attained and not improvable at both decompositions of $\psi_{3,3}$ and at $192$ decompositions of $\psi_{3,4}$, and largest $c$ exactly $1/2$ at every decomposition of $\psi_{4,4}$; the drops are realized by annihilation except at $30$ decompositions of $\psi_{3,4}$ where a projection merges two terms. Consistent with $c=1/3$ for every cell and does not decide it. What would refute $1/3$: a decomposition of some $\psi_{a,b}$ with fewer than $ab/4$ terms on which every projection with $|u_L|\ge2$ has drop below $b/3$ and every one with $|u_R|\ge2$ has drop below $a/3$; drops $o(b)$ and $o(a)$ would show that no proof can proceed two rows at a time. The second-layer form of the program's open target; the fixed-layer superquadratic question at $k=5$ is Farrokh's [[S0045]].

## Evidence

`attacks/dicke-program/proofs/quadratic_weight2.tex` (Problem); separability data `attacks/dicke-program/proofs/structured_rank/results/analysis_psi33.json`, `analysis_psi34.json`, `analysis_psi44.json`; `writeup/series/06i_w_products_exact_cells.tex` (Remark 8).

## History

- 2026-10-02 card created from the private note quadratic_weight2.tex and Note 6i, Remark 8.
- 2026-10-03 the implication to [[S0338]] is carded as [[S0355]] (via [[S0337]], [[S0320]]).
- 2026-10-03 qualification of the Description's data: at $a=3$ the $\frac13$-separability is forced for every $b\ge3$ ([[S0364]]) and the value $1/3$ at $(3,3)$ and $(3,6)$ is forced by the cap ([[S0363]], [[S0365]]), so the $(3,3)$ and $(3,4)$ data are not evidence. The informative fixed-$a$ form is [[S0368]]. The hypothesis of [[S0337]] is used only through differences of $\gamma$.
- 2026-11-23 rounds 57-59 adoption: round 57 card [[S37784]] shows the c-separability route contradicts the product conjecture (S0336 and S0339 cannot both hold).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
