---
id: S32867
aliases: [S32867]
kind: conjecture
title: R2 - liminf chi(D^n_2)/n > 1/2
status: stated
priority: high
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
related: [S0311, S0350, S0368, S1125, S32866]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, lower-bound, open]
lean:
statement_sha: 3609195bda238442
---

## Statement

$\liminf_{n\to\infty}\chi(D^n_2)/n>\frac12$.

## Description

Target R2 of round 52: a slope above the linear bound [[S0311]]. Implies [[S32866]]; implied by [[S1125]] and by $\lambda(a)>\frac12$ for one fixed $a$ ([[S0350]], via [[S0320]]). Reductions into it: [[S32870]] (linear-excess $W$-stability), [[S32872]] (good-triple form of [[S0368]]), [[S32874]] (superadditivity up to one).

## Evidence

`attacks/round52-first-rungs/00-brief.md`; `attacks/round52-first-rungs/03-d2-slope.md`.

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
