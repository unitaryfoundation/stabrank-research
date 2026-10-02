---
id: S0325
aliases: [S0325]
kind: computation
title: complete lists of optimal decompositions: 2 at (3,3), 11,208 in 483 orbits at (3,4), 39,453 in 597 orbits at (4,4)
status: proved
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0316, S0321, S0322, S0326]
related: []
proofs: [writeup/series/06i_w_products_exact_cells.tex, attacks/dicke-program/proofs/structured_rank/structured_rank.tex, attacks/dicke-program/proofs/structured_rank/DESIGN.md]
referees: []
superseded_by:
tags: [W-state, exact-values, computation, cross-check-pending]
statement_sha: e7f382a5e65187f9
---

## Statement

The optimal decompositions of $\psi_{a,b}$ and their orbits under the qubit permutations $S_a\times S_b$ are: (1) $\psi_{3,3}$ has $2$, each fixed by $S_3\times S_3$; (2) $\psi_{3,4}$ has $11{,}208$, forming $483$ orbits of sizes $1$ to $144$, two of them regular, every term of dimension at most $5$; (3) $\psi_{4,4}$ has $39{,}453$, forming $597$ orbits of sizes $1$ to $288$, none regular, every term of dimension at most $6$. Each list is closed under the Clifford symmetries of its target (qubit permutations, $S^{\otimes a}\otimes\mathbb 1$, $\mathbb 1\otimes S^{\otimes b}$, $K_a\otimes\mathbb 1$, $\mathbb 1\otimes K_b$, the side exchange when $a=b$) and under complex conjugation.

## Description

Note 6i, Proposition 7. The $(3,4)$ list is produced by the one-up route (every optimal decomposition of $\psi_{3,4}$ restricts to one of the $16{,}080$ minimal four-term decompositions of $g_2\otimes g_2$, enumerated by the item method; lift each); the $(4,4)$ list by the all-visible lift of the $(3,4)$ list. Checks: planted controls, seeded re-runs with content hashes, and closure of the lists under the full symmetry group. Completeness caveat: the $(3,4)$ list rests on the completeness of the item-method enumeration; an independent rank-$4$ enumeration at $(3,4)$ by the pod chain (`gamma_3b_data/pod_chain.sh`) is in progress and its list comparison is pending (`DESIGN.md`, Records). Everything in [[S0323]] and [[S0324]] inherits this caveat. Status is `proved` (attested by one method); it should move to `refereed` only when the independent list agrees.

## Evidence

`writeup/series/06i_w_products_exact_cells.tex` (Proposition 7); lists and hashes `attacks/dicke-program/proofs/structured_rank/results/` (`orbits_3_3.json`, `orbits_3_4.json`, `orbits_4_4.json`, `analysis_psi*.json`, `alldec4_gg_2_2.json`, `avlift_oneup_gg_3_3.json`); design and cost records `attacks/dicke-program/proofs/structured_rank/DESIGN.md`; pending cross-check `attacks/dicke-program/proofs/gamma_3b_data/README.md`.

## History

- 2026-10-02 card created from Note 6i of the Dicke series; independent cross-check of the (3,4) list pending (see Description).
