---
id: S0064
aliases: [S0064]
kind: theorem
title: chi(D^n_3) <= C(n,3)/14 (1+o(1))
status: refereed
date: 2026-09-27
round: attacks/round23-capture
uses: [S0001, S0004]
proofs: [attacks/round23-capture/REPORT.md]
referees: [attacks/round23-capture/REPORT.md]
tags: [Dicke, upper-bound]
statement_sha: 05d278c1f79e858c
---

## Statement

$\chi(D^n_3)\le\frac1{14}\binom n3(1+o(1))$.

## Description

Byproduct of round 23 (coordinator-verified, listed under "Proved and refereed" in the net result). Shows the cubic layer has rank at most a constant fraction of its support; the lower-bound programme asks for $n^{2+\epsilon}$ at $k=5$, far below $\binom n5$.

## Evidence

`attacks/round23-capture/REPORT.md` (Round-23 net result, Byproduct).

## History

- 2026-10-02 card created (backfill of round 23).
