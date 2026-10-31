---
id: S0363
aliases: [S0363]
kind: lemma
title: drop cap: a projection with |u_L| >= 2 has drop at most |T| - gamma(a-2,b) on any decomposition T of psi_{a,b}
status: refereed
priority: normal
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0337]
related: [S0336]
proofs: [attacks/dicke-program/proofs/separability_3b/REPORT.md, attacks/round36-referee/referee-N106.md]
referees: [attacks/round36-referee/referee-N111.md]
superseded_by:
tags: [W-state, structure, separability]
statement_sha: a6d0f3aaa9a954bd
---

## Statement

Let $a\ge2$, $b\ge1$, let $T$ be a decomposition of $\psi_{a,b}$ into stabilizer states, and let $(u,v,\epsilon)$ have $|u_L|\ge2$. Then the drop of $(u,v,\epsilon)$ on $T$ ([[S0337]]) is at most $|T|-\gamma(a-2,b)$, with $\gamma(0,b)=0$.

## Description

Proposition 1 of the report. The restriction computation in the proof of [[S0337]] read as an upper bound. For optimal $T$ the drops of type (L) are at most $\gamma(a,b)-\gamma(a-2,b)$, and by the side exchange those of type (R) at most $\gamma(a,b)-\gamma(a,b-2)$. Consequences: the largest $c$ at $\psi_{3,3}$ and at $\psi_{3,6}$ is at most $1/3$ and at $\psi_{4,4}$ at most $1/2$ without enumeration; the hypothesis of [[S0337]] is used only through these differences. Attained by the block decomposition of $\psi_{3,3l}$, $l$ even.

## Evidence

`attacks/dicke-program/proofs/separability_3b/REPORT.md` (Section 2); checked on every orbit of the complete lists at (3,3), (3,4), (4,4) (`validate_and_stats.py`) and on explicit families up to $b=12$ (`check_props.py`).

## History

- 2026-10-03 card created from `attacks/dicke-program/proofs/separability_3b/REPORT.md`; unrefereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N111.md`): Correct. N106's proof closes: $\langle00|_{ij}Q\psi_{a,b}=0$ for any $u_R$ and phase, so $\psi_{a-2,b}$ lies in a span of dimension at most $d$ of scalar stabilizer states. Checked at $(3,3)$: bound $1$ attained. |
