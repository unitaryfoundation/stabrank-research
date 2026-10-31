---
id: S0342
aliases: [S0342]
kind: computation
title: F2 flat ranks: rho_2(delta_{n,2}) = 2, 2, 3, 4 (n = 3..6), in {6,7} at n = 7; rho_2(delta_{n,3}) = 3, 3, 5 (n = 5..7); kappa = 4 at (3,3), (3,4), (4,4); rho_2 > chi at five cells
status: refuted
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0371]
related: [S0060, S0341, S0761, S0762, S0766]
proofs: [writeup/series/08c_obstructions_f2_flat_rank.tex, attacks/dicke-program/proofs/f2_and_profiles.tex, attacks/dicke-program/proofs/f2_flatrank_sat.py]
referees: []
superseded_by: S4230
tags: [Dicke, obstruction, F2, computation]
statement_sha: 03effb70c5569f85
---

## Statement

Let $\rho_2(f)$ be the least number of flat indicators summing to $f$ over $\mathbb F_2$, and $\kappa(a,b)=\rho_2(\delta_{a,1}\otimes\delta_{b,1})$. Then $\rho_2(\delta_{n,2})=2,2,3,4$ for $n=3,4,5,6$ and $\rho_2(\delta_{7,2})\in\{6,7\}$; $\rho_2(\delta_{n,3})=3,3,5$ for $n=5,6,7$; $\kappa(2,2)=1$, $\kappa(2,3)=2$, $\kappa(3,3)=\kappa(3,4)=\kappa(4,4)=4$. Consequently $\rho_2(\delta_{n,k})>\chi(D^n_k)$ at $(5,2)$, $(6,2)$, $(5,3)$, $(6,3)$, $(7,3)$, where $(\rho_2,\chi)=(3,2),(4,3),(3,2),(3,2),(5,3)$, so every minimal decomposition of $D^n_k$ at these cells has a coefficient of negative $\pi$-adic valuation: minimality does not force $\pi$-integrality.

## Description

Note 8c, Theorems 5 and 6 (route record). Lower bounds are unsatisfiability results of a SAT encoding (each flat a reduced row echelon system, flats ordered, membership parities constrained to the target); upper bounds are verified witness lists. Structure (Theorem 2): the edges of a flat form a disjoint union of cliques and complete bipartite graphs, a flat of dimension $d\ge3$ holds at most $\binom{d+1}2$ edges, and a decomposition of $\delta_{n,2}$ with $r\le\epsilon n^2$ flats contains a flat of dimension $\ge\sqrt{(1-1/n)/\epsilon}-2$ almost all of whose points are non-edges covered an even number of times. Proposition 4: $\rho_2(\delta_{n,2})=\Theta(n^2)$ if and only if $\kappa(a,a)=\Theta(a^2)$. The growth of $\rho_2(\delta_{n,2})$ is open; the $W$-state value $\rho_2(\delta_{n,1})=\lceil n/2\rceil$ is cited from the companion paper. Compare Farrokh's $\mathbb F_2$ shadow [[S0060]], which is the same quantity at $k=5$ with a $\Omega((n/\log n)^5)$ bound for the layer.

## Evidence

`writeup/series/08c_obstructions_f2_flat_rank.tex` (Theorems 2, 5, 6, Propositions 1, 3, 4); source `attacks/dicke-program/proofs/f2_and_profiles.tex`; scripts `attacks/dicke-program/proofs/f2_flatrank_sat.py`, `attacks/dicke-program/proofs/f2_flatrank_direct.py`, `attacks/dicke-program/proofs/f2_flatrank_targets.py`.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N49.md`, under this card.

## History

- 2026-10-02 card created from Note 8c of the Dicke series (closed route, exact values kept).
- 2026-10-04 `uses`: [[S0327]] replaced by [[S0371]] (S0327 deprecated and superseded by S0371 after the paper review of issue 1; the facts used here are unchanged).
- 2026-10-10 round 29 route 08 (referee route 21): the open value is settled, $\rho_2(\delta_{7,2})=7$ ([[S0766]], complete pivot search on the equivalent target on $\mathbb F_2^6$, re-run without symmetry reduction by the referee); $\rho_2(\delta_{7,3})=5$ re-proved by an independent SAT encoding; new value $\rho_2(\delta_{8,4})=5$ ([[S0761]], [[S0762]]). So $\rho_2>\chi$ also at $(7,2)$ and $(8,4)$.
- 2026-10-30 round 36 flag, not chased: referee N44 reports the sealed last clause fails for 'minimal' decompositions, as S0346 did (ten point masses of $\delta_{5,2}$); it is true for optimal ones. See attacks/round36-referee/referee-N44.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N49.md`): Wrong. Last clause false for Note 0's "minimal": the ten point masses of $\delta_{5,2}$ are minimal of depth $0$. True for optimal decompositions. All numerical values stand; every SAT lower bound rederived by hand. |
- 2026-10-31 Last clause fails for minimal decompositions: the ten point masses of $\delta_{5,2}$, attacks/round36-referee/referee-N49.md. All values stand in S4230; attacks/round36-referee/Y7-report.md.
