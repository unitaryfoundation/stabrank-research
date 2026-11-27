---
id: S0369
aliases: [S0369]
kind: computation
title: partial lists of optimal decompositions: 3,792 in 124 orbits at (3,5), 40 in 3 orbits at (3,6), with separability drops
status: proved
priority: archived
date: 2026-10-03
round: attacks/dicke-program
uses: [S0301, S0323, S0325, S0326, S0337]
related: [S0336, S0365]
proofs: [attacks/dicke-program/proofs/separability_3b/REPORT.md]
referees: []
superseded_by:
tags: [W-state, computation, separability]
statement_sha: 084cc824b539dcdc
---

## Statement

There are at least $3{,}792$ optimal decompositions of $\psi_{3,5}$ (124 orbits under $S_3\times S_5$) and at least $40$ of $\psi_{3,6}$ (3 orbits under $S_3\times S_6$). On these, the pairs (drop (L), drop (R)) are $(2,2)$ on $3{,}280$ and $(2,1)$ on $512$ at $(3,5)$, and $(2,1)$ on all $40$ at $(3,6)$, every maximal drop being realised by annihilated terms.

## Description

Section 4 of the report. The lists are partial: closure, under restriction and the complete all-visible lift, of the case-A one-up lifts of the complete (3,4) list ([[S0325]]), the sums of optimal decompositions of $\psi_{3,3}$ and $\psi_{3,2}$, and the block decomposition of $\psi_{3,6}$. Cases B1 and B2 of the one-up trichotomy at (3,5) are missing. Largest $c$: $2/3$ or $2/5$ at (3,5), $1/3$ at (3,6) (forced, [[S0365]]).

## Evidence

`attacks/dicke-program/proofs/separability_3b/` (`list_psi35_partial.json` sha256 0ad6dd2ca53cde27, `list_psi36_partial.json` sha256 23a3ed592b9c3dcc, `analysis_psi35.json`, `analysis_psi36.json`, logs).

## History

- 2026-10-03 card created from `attacks/dicke-program/proofs/separability_3b/REPORT.md`; unrefereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
