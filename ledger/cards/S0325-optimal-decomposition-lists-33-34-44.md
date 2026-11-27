---
id: S0325
aliases: [S0325]
kind: computation
title: complete lists of optimal decompositions: 2 at (3,3), 11,208 in 483 orbits at (3,4), 39,453 in 597 orbits at (4,4)
status: proved
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0316, S0321, S0372, S0326, S0373]
related: []
proofs: [writeup/series/06i_w_products_exact_cells.tex, attacks/dicke-program/proofs/structured_rank/structured_rank.tex, attacks/dicke-program/proofs/structured_rank/DESIGN.md, attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/SUMMARY.md]
referees: []
superseded_by:
tags: [W-state, exact-values, computation]
statement_sha: e7f382a5e65187f9
---

## Statement

The optimal decompositions of $\psi_{a,b}$ and their orbits under the qubit permutations $S_a\times S_b$ are: (1) $\psi_{3,3}$ has $2$, each fixed by $S_3\times S_3$; (2) $\psi_{3,4}$ has $11{,}208$, forming $483$ orbits of sizes $1$ to $144$, two of them regular, every term of dimension at most $5$; (3) $\psi_{4,4}$ has $39{,}453$, forming $597$ orbits of sizes $1$ to $288$, none regular, every term of dimension at most $6$. Each list is closed under the Clifford symmetries of its target (qubit permutations, $S^{\otimes a}\otimes\mathbb 1$, $\mathbb 1\otimes S^{\otimes b}$, $K_a\otimes\mathbb 1$, $\mathbb 1\otimes K_b$, the side exchange when $a=b$) and under complex conjugation.

## Description

Note 6i, Proposition 7. The $(3,4)$ list is produced by the one-up route (every optimal decomposition of $\psi_{3,4}$ restricts to one of the $16{,}080$ minimal four-term decompositions of $g_2\otimes g_2$, enumerated by the item method; lift each); the $(4,4)$ list by the all-visible lift of the $(3,4)$ list. Checks: planted controls, seeded re-runs with content hashes, and closure of the lists under the full symmetry group. The $(3,4)$ list was obtained by two independent enumerations that agree exactly as sets: the one-up route above, and the direct rank-$4$ item-method enumeration of the pod chain (`gamma_3b_data/pod_chain.sh`), which shares no step with it beyond the five-qubit dictionary and the rank-$3$ enumerator of Note 6e (Evidence, 2026-10-03). [[S0323]] and [[S0324]] inherit this. Status is `proved` (two independent computations, no referee file).

## Evidence

`writeup/series/06i_w_products_exact_cells.tex` (Proposition 7); lists and hashes `attacks/dicke-program/proofs/structured_rank/results/` (`orbits_3_3.json`, `orbits_3_4.json`, `orbits_4_4.json`, `analysis_psi*.json`, `alldec4_gg_2_2.json`, `avlift_oneup_gg_3_3.json`); design and cost records `attacks/dicke-program/proofs/structured_rank/DESIGN.md`; the independent enumeration `attacks/dicke-program/proofs/gamma_3b_data/README.md` and its pod record `attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/README.md`.

- 2026-10-03 Independent cross-check complete: the gamma(3,b) chain's item-method enumeration at rank 4 on $g_2\otimes g_3$ (`attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/`, content digest 29930ae532d7b816) agrees exactly as a set with the one-up list `attacks/dicke-program/proofs/structured_rank/results/oneup_gg_2_3.json` (sha256 7394285d29dec952): $11{,}208$ decompositions in each, $483$ orbits, none only in one of them; comparison log `attacks/dicke-program/proofs/structured_rank/results/logs/compare_gg_2_3.log`. The chain's own lifts certify $\chi(g_2\otimes g_4)\ge5$ (lift sha256 243d515e01784570) and $\chi(g_2\otimes g_5)\ge5$ (empty base list, sha256 2ef28b2d175472f0), a second certificate of $\gamma(3,5)=\gamma(3,6)=5$.

## History

- 2026-10-02 card created from Note 6i of the Dicke series; independent cross-check of the (3,4) list pending (see Description).
- 2026-10-03 the chain's independent item-method list (11,208 decompositions, 483 orbits) agrees exactly with the one-up list; `cross-check-pending` tag removed, chain record added as a second proof pointer.
- 2026-10-04 `uses`: [[S0322]] replaced by [[S0372]] (S0322 deprecated and superseded by S0372 after the paper review of issue 1; the facts used here are unchanged).
- 2026-10-04 third enumeration of the (3,4) list, complete by the slice lemma alone (two all-visible lifts from a rank-4 three-qubit base, `attacks/dicke-program/proofs/wproduct_chain/`, record sha256 4931962e713c510d...): 11,208, identical as a set to the two earlier lists; the paper's proof of completeness now rests on it. The 16,080 minimal four-term decompositions of g_2 (x) g_2 were re-derived independently there as well (record sha256 30ea1d0e7bf86e3b...).
- 2026-10-05 `uses` gains [[S0373]] (the slice lemma `lem:slice`, which this proof invokes; now machine-checked).
- 2026-10-27 proof pointer `attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/` (a directory) replaced by `attacks/dicke-program/proofs/gamma_3b_data/results/pod_2026-10-02/SUMMARY.md`: the raw records were removed from the repository under ledger rule 8; the summary carries the certified facts, run metadata and a SHA-256 manifest, and the records remain at git commit 337c0eb. Statement untouched.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
