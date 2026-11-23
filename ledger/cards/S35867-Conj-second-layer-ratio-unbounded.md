---
id: S35867
aliases: [S35867]
kind: conjecture
title: the second Dicke layer has unbounded slope - chi(D^n_2)/n -> infinity
status: stated
priority: high
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0004]
assumes: []
concludes: []
related: [S1125, S32866, S32867, S0338, S35861, S35862]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, lower-bound, open]
lean:
statement_sha: f57d6877e97fd331
---

## Statement

$\chi(D^n_2)/n\to\infty$ as $n\to\infty$.

## Description

The middle rung of the round-54 brief, between R2 ([[S32867]], $\liminf\chi(D^n_2)/n>\frac12$) and the milestone [[S1125]] ($n^{1+\epsilon}$). Implied by [[S1125]] (and by [[S0338]]); implies [[S32867]] and [[S32866]]. Reductions into it: S35862 (from W-stability at bounded linear excess, S35861). Duplicate check: no INDEX card with this statement was found by line 03 (S32866 is the weaker $\chi-n/2\to\infty$).

## Evidence

`attacks/round54-second-layer/00-brief.md` (the rungs); `attacks/round54-second-layer/03-adversary.md`, Section 1.3.

## History

- 2026-11-22 created in round 54 by line 03.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
