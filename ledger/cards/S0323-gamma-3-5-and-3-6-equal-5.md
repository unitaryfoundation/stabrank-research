---
id: S0323
aliases: [S0323]
kind: computation
title: gamma(3,5) = gamma(3,6) = 5
status: proved
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0317, S0319, S0325, S0326]
related: [S0339]
proofs: [writeup/series/06i_w_products_exact_cells.tex, attacks/dicke-program/proofs/structured_rank/DESIGN.md, attacks/dicke-program/proofs/gamma_3b_data/README.md, attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/SUMMARY.md]
referees: []
superseded_by:
tags: [W-state, exact-values, computation]
statement_sha: d31c159702ffba0d
---

## Statement

$\gamma(3,5)=5$ and $\gamma(3,6)=5$. Hence $\gamma(a,b)\ge5$ for all $a\ge3$, $b\ge5$; the additive bound $\lceil a/2\rceil+\lceil b/2\rceil-1$, which equals $4$ at both cells, is strict at both; and $\gamma(a,b)\ge ab/4$ holds at every cell with $ab\le20$.

## Description

Note 6i, Theorem 6. Upper bound: the stored five-term decomposition of $\psi_{3,6}$ of Note 6b (annealed, re-verified exactly) restricted on one coordinate of $R$. Lower bound at $(3,5)$: the exhaustive lift of the complete $(3,4)$ list ([[S0325]]) produces no four-term decomposition, and by the slice lemma every four-term decomposition of $\psi_{3,5}$ would be such a lift; $(3,6)$ by restriction. Settles the first question of Note 6e, Problem 9. The $(3,4)$ list it rests on ([[S0325]]) was obtained by two independent enumerations that agree exactly, and the second enumeration's own lifts certify both lower bounds again (Evidence, 2026-10-03). Status `proved`, not `refereed` (no referee file). Consequence for the slopes ([[S0350]]): $\gamma(3,6)=4$ would have given $c^{**}\le2/9$ and refuted $c^{**}=1/4$; it does not.

## Evidence

`writeup/series/06i_w_products_exact_cells.tex` (Theorem 6); lift records `attacks/dicke-program/proofs/structured_rank/results/avlift_oneup_gg_2_4.json`, orbit list `attacks/dicke-program/proofs/structured_rank/results/orbits_3_5.json`; the five-term witness of $\psi_{3,6}$ in `attacks/dicke-program/proofs/w_tensor_w_data/`.

- 2026-10-03 Independent cross-check complete: the gamma(3,b) chain's item-method enumeration at rank 4 on $g_2\otimes g_3$ (`attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/`, content digest 29930ae532d7b816) agrees exactly as a set with the one-up list `attacks/dicke-program/proofs/structured_rank/results/oneup_gg_2_3.json` (sha256 7394285d29dec952): $11{,}208$ decompositions in each, $483$ orbits, none only in one of them; comparison log `attacks/dicke-program/proofs/structured_rank/results/logs/compare_gg_2_3.log`. The chain's own lifts certify $\chi(g_2\otimes g_4)\ge5$ (lift sha256 243d515e01784570) and $\chi(g_2\otimes g_5)\ge5$ (empty base list, sha256 2ef28b2d175472f0), a second certificate of $\gamma(3,5)=\gamma(3,6)=5$.

## History

- 2026-10-02 card created from Note 6i of the Dicke series; rests on the (3,4) list whose independent cross-check is pending.
- 2026-10-03 the independent chain enumeration agrees with the (3,4) list and re-certifies gamma(3,5) >= 5 and gamma(3,6) >= 5; `cross-check-pending` tag removed, chain record added as a second proof pointer.
- 2026-10-27 proof pointer `attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/` (a directory) replaced by `attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/SUMMARY.md`: the raw records were removed from the repository under ledger rule 8; the summary carries the certified facts, run metadata and a SHA-256 manifest, and the records remain at git commit 337c0eb. Statement untouched.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
