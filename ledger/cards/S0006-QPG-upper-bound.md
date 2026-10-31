---
id: S0006
aliases: [S0006]
kind: theorem
title: QPG upper bound chi(T^n) = O(3^(n/4)), alpha <= 0.3963
status: refereed
date: 2021-01-01
round: literature
uses: [S0001, S0007]
proofs: ["literature: Qassim, Pashayan, Gosset, Quantum 5 (2021) 606"]
referees: ["literature: published and peer reviewed", attacks/round36-referee/referee-N39.md]
tags: [T-state, literature, upper-bound]
statement_sha: 71dbbad25ec7f5cf
---

## Statement

$\chi(T^{\otimes n})\le C\cdot3^{n/4}$ for an absolute constant $C$; hence the stabilizer-rank exponent $\alpha=\limsup_n\log_2\chi(T^{\otimes n})/n$ satisfies $\alpha\le\log_2(3)/4\approx0.3963$.

## Description

The record upper bound. Mechanism: $\chi(\mathrm{cat}_6)\le3$ ([[S0007]]) plus a contraction identity, i.e. the $(r,b)=(3,4)$ instance of the uniform-lift recursion [[S0014]]. Beating it requires an $(r,b)$ with $\log_2 r/b<0.3963$; all such targets with $b\le6$ are closed by [[S0019]], [[S0020]].

## Evidence

Literature: QPG 2021, Table 1 and Theorem on cat states.

## History

- 2026-10-02 card created (seed).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N39.md`): Correct. Paper not opened; every clause re-derived by hand from QPG eq. (5) and the contraction identity, $C=16/3$ works. |
