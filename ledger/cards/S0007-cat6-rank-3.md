---
id: S0007
aliases: [S0007]
kind: theorem
title: chi(cat_6) <= 3 (QPG)
status: refereed
date: 2021-01-01
round: literature
uses: [S0001, S0002]
proofs: ["literature: Qassim, Pashayan, Gosset, Quantum 5 (2021) 606", attacks/round11-fibre-sa/n7/pair_recursion.py]
referees: ["literature: published, peer reviewed", attacks/round36-referee/referee-N75.md]
tags: [T-state, cat, literature]
statement_sha: 60fcc84b71fd5959
---

## Statement

$|\mathrm{cat}_6\rangle$ is a linear combination of three stabilizer states: $\chi(\mathrm{cat}_6)\le3$.

## Description

QPG's explicit decomposition. With [[S0018]] ($\chi(\mathrm{cat}_m)\ge\chi(\mathrm{cat}_{m-2})+1$) it is sharp: $\chi(\mathrm{cat}_6)=3$. Round 15 explains why 6 is the last $m$ for which $\mathrm{cat}_m$ lies in the span of the 18 symmetric stabilizer rays (which see only $|x|\bmod4$).

## Evidence

Literature; re-verified numerically to $10^{-15}$ in `attacks/round11-fibre-sa/n7/pair_recursion.py`.

## History

- 2026-10-02 card created (seed).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N75.md`): Correct. Hand check of QPG's identity: the three-term sum has amplitudes $2^{-5/2}i^{w/2}$ at $w=0,2,4,6$, zero at odd $w$; all three terms are stabilizer states. |
