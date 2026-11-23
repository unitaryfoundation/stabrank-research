---
id: S34137
aliases: [S34137]
kind: theorem
title: reduction, SC (sparse covering of a positive fraction of triples) implies chi(D^n_3) >= (theta/7) n^(1+eps)
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
assumes: [S34135]
concludes: [S33281]
related: [S34131, S34132]
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md]
referees: []
superseded_by: S34370
tags: [Dicke, third-layer, reduction]
lean:
statement_sha: 6d782952884e0152
---

## Statement

If [[S34135]] holds with constants $\varepsilon,\theta$, then $\chi(D^n_3)\ge\theta\binom n3n^{-2+\varepsilon}\ge\frac\theta7n^{1+\varepsilon}$ for all large $n$; in particular [[S34136]] holds.

## Description

Double counting: each term with $|A_j\cap L_3|\le n^{2-\varepsilon}$ covers at most $n^{2-\varepsilon}$ triples, and at least $\theta\binom n3$ triples are covered by such terms. The content lies in the hypothesis, which by [[S34131]] and [[S34132]] is a statement about the exact cancellation of the junk on weights $7,11,\dots$.

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C6.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S34370 (referee).
