---
id: S0021
aliases: [S0021]
kind: question
title: exact value of chi(T^7) in {7,8,9}
status: stated
priority: parked
date: 2026-09-19
round: attacks/round16-ideas
uses: [S0013, S0017]
related: [S0019]
tags: [T-state, exact-values, open]
statement_sha: 404eaee0aea331fc
---

## Statement

Determine $\chi(T^{\otimes7})\in\{7,8,9\}$.

## Description

Known: $7\le\chi(T^{\otimes7})\le9$ ([[S0017]], [[S0013]]). Rank 8 was not found by the fibre annealer ($ZZ$ pair slices $(6,2)$ and $(7,1)$, $-XX$ slice; floors $0.14$–$0.23$). A rank-8 decomposition must break all 4-block termwise symmetry (round 16). Value 7 would need a lower-bound method beyond [[S0016]]; the projection-lift enumeration that settled $n=5,6$ needs the other 7-qubit classes' projected ranks $\ge6$.

## Evidence

`attacks/round11-fibre-sa/README.md` (search table), `attacks/round16-ideas/README.md`.

## History

- 2026-10-02 card created (seed).
- 2026-10-02 parked: user is no longer interested in finite instances; the exponent is the target.
