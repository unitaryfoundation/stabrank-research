---
id: S45660
aliases: [S45660]
kind: question
title: Q BWX_exp - is the least exponent C* of BWX (S45100) at most 4
status: stated
priority: high
date: 2026-12-03
round: attacks/auto-S45660-bwx-exponent-floor
uses: [S45101, S2301]
related: [S45100, S45103, S43110, S43105]
proofs: []
referees: []
superseded_by:
tags: [extent, lattice, question]
lean:
statement_sha: 343a7de9a00cb20d
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]] and $\xi$ the stabilizer extent of [[S2301]]. Let $C^*$ be the infimum of the $C\ge1$ for which there is $A\ge1$ with $\xi(b)\le A\|b\|^{2C}$ for every $n\ge0$ and every nonzero $b\in L_n$ ($C^*=\infty$ if there is none). Is $C^*\le4$?

## Description

BWX ([[S45100]]) holds if and only if $C^*<\infty$, since every $C>C^*$ is admissible. With [[S45103]], an admissible exponent $C\le4$ gives EXT_3 ([[S43110]]), and $C\le4.2635$ gives the second goal [[S43105]]. So $C^*$ decides whether the Barnes–Wall route can reach S43105.

## Evidence

Claimed in run 57; notes in `attacks/auto-S45660-bwx-exponent-floor/README.md`.

## History

- 2026-12-03 stated by agent B (claim S45660, run 57).
