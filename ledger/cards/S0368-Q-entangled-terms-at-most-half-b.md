---
id: S0368
aliases: [S0368]
kind: question
title: do optimal decompositions of psi_{3,b} have at most (1/2 - eps) b terms entangled across L | R without L-local X-symmetry? (would give lambda(3) > 1/2)
status: stated
priority: parked
date: 2026-10-03
round: attacks/dicke-program
uses: [S0301, S0350, S0367]
related: [S0336, S0338, S0366]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound]
statement_sha: 1fee8f691d940e8b
---

## Statement

Are there $\varepsilon>0$ and $b_0$ such that every optimal decomposition $T$ of $\psi_{3,b}$ with $b\ge b_0$ has $|T_E|\le(\frac12-\varepsilon)b$, with $T_E$ as in [[S0367]]? A positive answer gives $\lambda(3)\ge\frac12+\frac{2\varepsilon}{49}$.

## Description

The missing lemma of the report, the fixed-$a$ form of [[S0336]]. At $a=3$ the separability of [[S0336]] holds trivially through type (R) ([[S0364]]), and linear drops of type (L) on all optimal decompositions would imply $\lambda(3)>\frac12$, so the question at $a=3$ is the slope. The stronger bound $|T_E|\le(\frac13-\varepsilon)b$ gives drops of type (L) at least $\varepsilon b/24-O(1)$. A negative answer with $\lambda(3)=\frac12$ would make all drops of type (L) $o(b)$ at $a=3$. Data: $|T_E|/b$ is $0$ at (3,3), reaches $1/2$ at (3,4) on $2{,}100$ of $11{,}208$ optimal decompositions, and is at most $1/5$ and $0$ on the partial lists at (3,5) and (3,6).

## Evidence

`attacks/dicke-program/proofs/separability_3b/REPORT.md` (Section 3), `structure_complete_cells.json`, `analysis_psi35.json`, `analysis_psi36.json`.

## History

- 2026-10-03 card created from `attacks/dicke-program/proofs/separability_3b/REPORT.md`; unrefereed.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
