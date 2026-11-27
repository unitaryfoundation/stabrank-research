---
id: S33536
aliases: [S33536]
kind: theorem
title: an l2 bound on normalized coefficients of near-optimal W decompositions implies weak W-stability (bounded excess) and W-mass stability WM (linear excess)
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33060, S33531]
assumes: [S33537, S33538]
concludes: [S33230, S33122]
related: [S33127, S33062, S33532, S33534]
proofs: [attacks/round52-first-rungs/30-adaptive-w-stability.md]
referees: []
superseded_by: S33681
tags: [W-state, stability, reduction, NORM-BASED]
lean:
statement_sha: 7116c96aa7a1fe23
---

## Statement

(a) [[S33537]] implies [[S33230]]: if $C$ is its constant and $w$ is the least integer with $(w+2)^22^{-w-1}<1/C$, then $\mathrm{ex}_w(m)>K$ for all $m\ge\max(m_K,2K+2)$. (b) [[S33538]] implies [[S33122]] with $\epsilon'=\min(\epsilon,\frac12)$ and $\eta=1/(2C(w_C+1)^2)$, where $w_C$ is the least integer with $(w_C+2)^22^{-w_C-1}\le\frac1{2C}$.

## Description

Proposition 10 of the route file. (a): a decomposition with all support dimensions $\ge D=w+1$ and at most $\lceil m/2\rceil+K\le m$ terms would give $m\le C|S|(D+1)^22^{-D}<m$ by [[S33531]](i). (b): [[S33531]](iv). With [[S33127]], (b) gives R1 and R2; with [[S33062]], (a) gives $\chi(D^n_2)-\frac n2\to\infty$. The hypotheses are coefficient statements (no heavy cancellation in near-optimal decompositions), true on all known families with $C\le2$.

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Section 1.8.

## History

- 2026-11-22 created in round 52 (wave 3) by line 30.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S33681 (referee).
