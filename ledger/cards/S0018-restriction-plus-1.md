---
id: S0018
aliases: [S0018]
kind: theorem
title: chi(T^n) >= chi(T^(n-2)) + 1 and the cat analogue
status: refereed
date: 2026-09-19
round: attacks/round16-ideas
uses: [S0001, S0002]
proofs: [attacks/round16-ideas/README.md]
tags: [T-state, cat, lower-bound]
referees: [attacks/round37-referee/referee-R22.md]
statement_sha: 86fed4361afeabd1
---

## Statement

$\chi(T^{\otimes n})\ge\chi(T^{\otimes(n-2)})+1$ for $n\ge3$, and $\chi(\mathrm{cat}_m)\ge\chi(\mathrm{cat}_{m-2})+1$ for $m\ge3$.

## Description

Two-qubit restriction costs at least one term. Makes QPG's $\chi(\mathrm{cat}_6)\le3$ sharp ($\mathrm{cat}_2$ is a stabilizer state, so $\chi(\mathrm{cat}_4)\ge2$, $\chi(\mathrm{cat}_6)\ge3$).

## Evidence

`attacks/round16-ideas/README.md`.

## History

- 2026-10-02 card created (seed).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R22.md`): Minor. Both bounds rederived: singlet contraction at a stabilizer with an identity site; cat types (1)-(3) with projection-separation. The pointer is a log whose routes 20, 23, 25 are pruned; cite `writeup/tclass/note.tex`. |
