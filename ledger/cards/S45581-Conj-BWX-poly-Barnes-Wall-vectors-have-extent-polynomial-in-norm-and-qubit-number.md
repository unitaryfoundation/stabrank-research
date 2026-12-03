---
id: S45581
aliases: [S45581]
kind: conjecture
title: Conj BWX_poly - Barnes-Wall lattice vectors have stabilizer extent polynomial in their norm and in the number of qubits, xi(b) <= A (n+1)^C1 ||b||^(2 C2)
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S45580-bwx-quasi-polynomial
uses: [S45101, S2301]
related: [S45100, S45580, S45582, S45584, S42120]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, lattice, conjecture]
lean:
statement_sha: 81e39707242f6d2e
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]] and $\xi$ the stabilizer extent of [[S2301]]. Conjecture BWX_poly: there are constants $A\ge1$ and $C_1,C_2\ge0$ such that for every $n\ge1$ and every nonzero $b\in L_n$,
$$\xi(b)\le A\,(n+1)^{C_1}\,\|b\|^{2C_2}.$$

## Description

**Use.** BWX_poly implies [[S42120]] (polynomial rank-extent, degree $1+2C_1+C_2$) by [[S45584]], and so the goal S41800 through the refereed chains of S42120.

**Between BWX and BWX_qp.** BWX ([[S45100]]) is the case $C_1=0$ ([[S45585]]). BWX_poly implies BWX_qp ([[S45580]]) with $a=1$ ([[S45586]]).

## Evidence

Implied by BWX. Not proved.

## History

- 2026-12-03 stated by agent B (claim S45580, PR 170, run 55).
