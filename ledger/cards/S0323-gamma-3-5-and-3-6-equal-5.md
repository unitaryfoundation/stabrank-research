---
id: S0323
aliases: [S0323]
kind: computation
title: gamma(3,5) = gamma(3,6) = 5
status: proved
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0317, S0319, S0325, S0326]
related: [S0339]
proofs: [writeup/series/06i_w_products_exact_cells.tex, attacks/dicke-program/proofs/structured_rank/DESIGN.md, attacks/dicke-program/proofs/gamma_3b_data/README.md]
referees: []
superseded_by:
tags: [W-state, exact-values, computation, cross-check-pending]
statement_sha: d31c159702ffba0d
---

## Statement

$\gamma(3,5)=5$ and $\gamma(3,6)=5$. Hence $\gamma(a,b)\ge5$ for all $a\ge3$, $b\ge5$; the additive bound $\lceil a/2\rceil+\lceil b/2\rceil-1$, which equals $4$ at both cells, is strict at both; and $\gamma(a,b)\ge ab/4$ holds at every cell with $ab\le20$.

## Description

Note 6i, Theorem 6. Upper bound: the stored five-term decomposition of $\psi_{3,6}$ of Note 6b (annealed, re-verified exactly) restricted on one coordinate of $R$. Lower bound at $(3,5)$: the exhaustive lift of the complete $(3,4)$ list ([[S0325]]) produces no four-term decomposition, and by the slice lemma every four-term decomposition of $\psi_{3,5}$ would be such a lift; $(3,6)$ by restriction. Settles the first question of Note 6e, Problem 9. Completeness caveat inherited from [[S0325]]: the $(3,4)$ list's independent cross-check is pending; status `proved`, not `refereed`. Consequence for the slopes ([[S0350]]): $\gamma(3,6)=4$ would have given $c^{**}\le2/9$ and refuted $c^{**}=1/4$; it does not.

## Evidence

`writeup/series/06i_w_products_exact_cells.tex` (Theorem 6); lift records `attacks/dicke-program/proofs/structured_rank/results/avlift_oneup_gg_2_4.json`, orbit list `attacks/dicke-program/proofs/structured_rank/results/orbits_3_5.json`; the five-term witness of $\psi_{3,6}$ in `attacks/dicke-program/proofs/w_tensor_w_data/`.

## History

- 2026-10-02 card created from Note 6i of the Dicke series; rests on the (3,4) list whose independent cross-check is pending.
