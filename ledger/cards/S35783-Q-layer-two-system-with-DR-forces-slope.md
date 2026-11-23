---
id: S35783
aliases: [S35783]
kind: question
title: Q-DR - does every configuration of even flats satisfying the layer-2 system and the dichotomy-restriction inequality have at least (1/2 + eps) n members
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S35780, S35781]
assumes: []
concludes: []
related: [S35782, S32867, S1125]
proofs: []
referees: []
superseded_by: S36030
tags: [Dicke, second-layer, open, combinatorics]
lean:
statement_sha: a2ad5efa2473065a
---

## Statement

Is there $\epsilon>0$ such that, for all large $n$, every finite multiset of even affine flats in $\mathbb F_2^n$, each with an assigned phase class and junk count, that satisfies every inequality listed in [[S35780]] with restriction values $\lfloor n/2\rfloor+1$ and the inequality of [[S35781]] for $g=\delta_{n,2}$ at every flat, has at least $(\frac12+\epsilon)n$ members?

## Description

A yes gives R2 ([[S32867]]), since every linearly independent decomposition of $\delta_{n,2}$ yields such a configuration; R2 does not give a yes, so this is not a restatement of the target. Known: the least size lies between $\lfloor n/2\rfloor+1$ and $\frac{3n}2+O(\log n)$ ([[S35782]]); without [[S35781]] it is $\lfloor n/2\rfloor+O(\log n)$ ([[S35780]]). A no needs $(\frac12+o(1))n$ flats such that every large flat lying in some member and containing a weight-2 point is densely covered by partial members or meets at least $\chi$ of its restriction many of them.

## Evidence

`attacks/round54-second-layer/01-inequality-system.md`, Section 2.

## History

- 2026-11-22 created in round 54 by line 01.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); deprecated in favour of S36030 (referee).
