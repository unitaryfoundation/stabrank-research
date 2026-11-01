---
id: S0069
aliases: [S0069]
kind: question
title: is E(h) superlinear?
status: deprecated
priority: normal
date: 2026-09-28
round: attacks/round23-capture
uses: [S0039, S0068]
related: [S0067]
tags: [exact, capture, open]
superseded_by: S3444
statement_sha: 9b36283c7e0864f7
---

## Statement

Is $E(h)\ge h^{1+c}$ for some $c>0$? (Any $E(h)\ge(h/2)^{1/\epsilon}$ with $\epsilon<1$ is what 47.1($\epsilon$) requires.)

## Description

The exact sub-problem behind single-flat point capture [[S0067]]: a necessary condition, open even in exact form beyond linear. Known: $E(h)\ge h/2+1$ ([[S0068]]), $E(6t)\le7^t$ so $E$ is at most $h^{\log_67}$-ish along that family; Conj 6.3 (every minimal spanning family has an admissible $e$ with $r(e)\le f(p)$) is equivalent to superlinearity (referee 58). Obstacle: Warning gives value coincidences, while $r(e)$ needs coincidences of the linear maps.

## Evidence

`attacks/round23-capture/REPORT.md` (Routes 52, 53, 58).

## History

- 2026-10-02 card created (backfill of round 23).
- 2026-10-31 Answered: S3444 gives $E(h)\ge h^2/(32\log_2(2h))$, which is superlinear.
