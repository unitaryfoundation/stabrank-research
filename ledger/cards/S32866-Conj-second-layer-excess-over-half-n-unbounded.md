---
id: S32866
aliases: [S32866]
kind: conjecture
title: chi(D^n_2) - n/2 tends to infinity
status: stated
priority: high
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
related: [S0311, S32860, S32867, S1125]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, lower-bound, open]
lean:
statement_sha: 799e187d0a23f549
---

## Statement

$\chi(D^n_2)-\frac n2\to\infty$ as $n\to\infty$.

## Description

Target (1) of round 52 (R2 in its weakest form). The best unconditional bound is $\lfloor n/2\rfloor+1$ ([[S32860]]), one above [[S0311]]. Implied by [[S32867]] and by [[S1125]]; follows from the $W$-stability conjecture [[S32865]] ([[S32868]]).

## Evidence

`attacks/round52-first-rungs/00-brief.md` (R2); `attacks/round52-first-rungs/03-d2-slope.md`.

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
