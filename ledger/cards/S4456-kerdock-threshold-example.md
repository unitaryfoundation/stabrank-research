---
id: S4456
aliases: [S4456]
kind: proposition
title: Dependent family of s = 2^m + 1 phases with every pair orthogonal or of rank log2(s-1)
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4270]
assumes: []
concludes: []
related: [S2300, S4450]
proofs: [attacks/round39-fullsupport/L01-note.md]
referees: [attacks/round39-fullsupport/referee-T02.md]
superseded_by:
tags: [example, full-support, gram, threshold, round39]
lean:
statement_sha: 635cda99ee1212cb
---

## Statement

For every $m\ge1$ there are $s=2^m+1$ distinct quadratic phases on $\mathbb F_2^m$, necessarily linearly dependent, such that every pair is orthogonal or has difference of symmetric forms of rank $m=\log_2(s-1)$ and overlap of modulus $(s-1)^{-1/2}$.

## Description

Use $S_a(x,y)=\mathrm{Tr}(axy)$ on $\mathbb F_{2^m}$, a linear space of symmetric forms, all nonzero ones nondegenerate, and a phase $\theta_a$ with form $S_a$ for each $a$, plus $\theta_0\chi$ for one nontrivial character.

Pairwise conditions cannot give near-orthogonality below rank scale $\log_2s$, against the Gershgorin scale $2\log_2s$. So the threshold of S2300 can be improved by at most a factor $2$ in rank, or $s^{1/2}$ in overlap. The conclusion of the simple statement survives on this family: the span is all functions, and $\mathcal B=s-1$. This bounds the method, not the density.

## Evidence

`attacks/round39-fullsupport/L01-note.md`, Section 7, Proposition 7.1, with the case $m=1$ checked.

## History

- 2026-10-31 created in round 39 by agent L01.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T02.md`): Correct. $\mathrm{Tr}(axy)$ forms are additive and nondegenerate, so every pair has rank $m$ and overlap $2^{-m/2}$, except one orthogonal pair. $2^m+1$ distinct phases sit in dimension $2^m$. Checked at $m=1,2$. |
