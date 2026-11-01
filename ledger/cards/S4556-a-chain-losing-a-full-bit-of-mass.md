---
id: S4556
aliases: [S4556]
kind: proposition
title: Average cost of a whole chain is at least 1/F, and on even blocks in the X frame the conditional mass of a code loses a full bit per generator
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S2300, S4550, S4551, S4554]
assumes: []
concludes: []
related: [S2301, S4552]
proofs: [attacks/round40-conditioning/M02-note.md]
referees: [attacks/round40-conditioning/referee-U04.md]
superseded_by:
tags: [T-state, tightness, block-elimination, round40]
lean:
statement_sha: 2ea42e22a49fdc1f
---

## Statement

Let $v=T^{\otimes n}$, $F=\cos^2(\pi/8)$. (1) Along any sequence of Pauli projections from $v$ to a nonzero vector in a one-dimensional code, $\xi(w)/\|w\|^2$ falls from $F^{-n}$ to $1$ in at most $n$ steps that change the code of the projector $\Pi$ of S4554(1), so the geometric mean of its ratio per such step is at least $F^{-1}$. (2) Let $B_1,\dots,B_\ell\subseteq[n]$ be disjoint of size $m$, $A=\langle X^{B_1},\dots,X^{B_\ell}\rangle$, $u=|+\rangle^{\otimes n}$. Then $\|P_Av\|^2=(\frac{1+2^{-m/2}}2)^\ell$, $P_Au=u$, $|\langle u,v\rangle|^2=F^n$, and $F^{-n}(\frac{1+2^{-m/2}}2)^\ell\le\xi(P_Av)/\|P_Av\|^2\le F^{-n}$.

## Description

(1) says a cost $1+o(1)$ per block cannot hold along a whole chain. (2) is the exact configuration where flatness does not help the accounting of S4552: the conditional mass of the one-dimensional code $\mathbb Cu$ grows by $\frac2{1+2^{-m/2}}$ per generator, so one bit per generator is exact for the mass, although the true cost in extent lies between $1$ and that factor. The sign decides: $g=+X^B$ removes $u$, $g=-X^B$ keeps it. One can choose a good sign once, but the product of two good generators is bad, so signs cannot be kept along a chain.

## Evidence

`attacks/round40-conditioning/M02-note.md`, Section 7, Proposition 7.1.

## History

- 2026-10-31 created in round 40 by agent M02.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U04.md`): Minor. Clause (2) is exact. Clause (1) omits that steps not changing $\Pi$ have ratio $1$; repair below. For noncommuting sequences the image code can change more than $n$ times. |
