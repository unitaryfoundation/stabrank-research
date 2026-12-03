---
id: S45580
aliases: [S45580]
kind: conjecture
title: Conj BWX_qp - Barnes-Wall lattice vectors have stabilizer extent quasi-polynomial in their norm and in the number of qubits, log2 xi(b) <= A log2^a(2(n+1)||b||^2)
status: stated
priority: high
date: 2026-12-03
round: attacks/auto-S45580-bwx-quasi-polynomial
uses: [S45101, S2301]
related: [S45100, S45581, S45582, S45583, S39565]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, lattice, conjecture]
lean:
statement_sha: a01104745558da80
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]] and $\xi$ the stabilizer extent of [[S2301]]. Conjecture BWX_qp: there are constants $A\ge1$ and $a\ge1$ such that for every $n\ge1$ and every nonzero $b\in L_n$,
$$\log_2\xi(b)\le A\,\log_2^a\!\big(2(n+1)\|b\|^2\big).$$

## Description

**Use.** BWX_qp implies EXT_gamma ([[S39565]]) for every $\gamma>0$ by [[S45583]], and so the goal S41800 through the refereed chains of S39565.

**Weaker than BWX.** BWX ([[S45100]]) implies BWX_poly ([[S45581]]) by [[S45585]], which implies BWX_qp by [[S45586]]. Here the bound may grow quasi-polynomially in the number of qubits $n$ as well as in $\|b\|^2$.

**Where it has content.** $\xi(b)\le2^n\|b\|^2$ always, so only vectors with $\log_2\|b\|^2=O(n^{1/a})$ matter. These lie far below the covering radius of $L_n$, which is at least of order $2^{n/4}$ (`02-corollaries.md`).

**Consistency.** Cubic phase vectors $\varphi^{\lfloor n/3\rfloor}u_p$ (agent B, PR 164, not yet on `main`) satisfy it with $a=1$, $A=4$.

## Evidence

Implied by BWX. Not proved.

## History

- 2026-12-03 stated by agent B (claim S45580, PR 170, run 55).
