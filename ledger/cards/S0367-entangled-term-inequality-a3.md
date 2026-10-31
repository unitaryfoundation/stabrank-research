---
id: S0367
aliases: [S0367]
kind: theorem
title: entangled-term inequality at a = 3: 49 |T| >= 51 ceil(b/2) - 2 |T_E| for decompositions of psi_{3,b} over D(3,b)
status: refereed
priority: normal
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0326, S0030, S0337, S0363]
related: [S0336, S0350, S0317]
proofs: [attacks/dicke-program/proofs/separability_3b/REPORT.md, attacks/round36-referee/referee-N106.md]
referees: [attacks/round36-referee/referee-N111.md]
superseded_by:
tags: [W-state, lower-bound, structure]
statement_sha: b43d2e2d3f5347f5
---

## Statement

Let $T\subseteq\mathcal D(3,b)$ be a decomposition of $\psi_{3,b}$, and let $T_E$ be the set of terms $s\in T$ whose $L$-support (the set of $x_L$ over the support of $s$) has at least two points and whose Lagrangian contains no $(u,v)$ with $u_R=0$, $v_R=0$, $u\ne0$. Then $49\,|T|\ge51\lceil b/2\rceil-2\,|T_E|$.

## Description

Theorem 5 of the report. Row count (each of the three rows needs $\lceil b/2\rceil$ terms; a term with one-point $L$-support serves one row) against a pigeonhole over the $24$ pairs (class of $L$-local Pauli with nonzero $X$-part, sign), which gives a projection of type (L) with drop at least $|T_X|/24$, capped by [[S0363]]. Decompositions without entangled terms, in particular all product-term decompositions, have at least $\frac{51}{49}\lceil b/2\rceil$ terms: the first slope above $\frac12$ at $a=3$ in a restricted class. Unconditionally it gives nothing beyond [[S0317]]; the gap is [[S0368]].

## Evidence

`attacks/dicke-program/proofs/separability_3b/REPORT.md` (Section 3); `check_props.py` (inequalities (i) to (iii) on explicit families up to $b=12$); `structure_complete_cells.json`.

## History

- 2026-10-03 card created from `attacks/dicke-program/proofs/separability_3b/REPORT.md`; unrefereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N111.md`): Correct. N106's proof closes with the sealed constants: row count, $12$ classes times $2$ signs through $Z_Ls=-s$, S0363 at $a=3$, giving exactly $51\lceil b/2\rceil\le49|T|+2|T_E|$. |
