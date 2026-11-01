---
id: S4554
aliases: [S4554]
kind: theorem
title: Anatomy of Pauli recursions - any product of Pauli projections is a Clifford times one code projector, depth at most n, and for T the certificate barrier holds for all stabilizer states
status: refereed
priority: high
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S2300, S4455, S4270]
assumes: []
concludes: []
related: [S2301, S4394, S4476, S4550, S4551, S4552, S4553]
proofs: [attacks/round40-conditioning/M02-note.md]
referees: [attacks/round40-conditioning/referee-U04.md]
superseded_by:
tags: [barrier, block-elimination, T-state, certificate, round40]
lean:
statement_sha: f0d35714a9c3d486
---

## Statement

Let $g_1,\dots,g_m$ be signed Hermitian $n$-qubit Paulis, $Q_g=\frac{I-g}2$, $M=Q_{g_m}\cdots Q_{g_1}\ne0$. (1) $M=cU\Pi$ with $c>0$, $U$ a Clifford and $\Pi$ the projector of a stabilizer code. (2) The kernel of the partial products changes at most $n$ times, and $Ms=0$ iff $\Pi s=0$. (3) If $M$ kills every term of a list of stabilizer states and $MT^{\otimes n}\ne0$, then some stabilizer state is orthogonal to every term and not to $T^{\otimes n}$. (4) For every $n\ge1$ and real $t\ge\frac23n^2+2n+3$ there are at most $t$ full-support stabilizer states such that no stabilizer state is orthogonal to all of them.

## Description

Why flatness cannot change the exponent. Whatever the cost per block, even cost $1$, a chain has at most $n$ proper steps. A cluster certified by merging at threshold $(2t)^{-1}$ has guaranteed size $1+\frac{\log_2d}{2L}$ with $\log_2d<n-j$ at depth $j$, $L=\log_2(2t)$. So the output of such a chain is at most $n+\frac{n(n+1)}{4L}$. S4552 is within a factor $2/\beta=8.8$ of this. The exponent $2$ at $T$ is (depth $n$) times (block $n/L$), not the factor $2$ per block. Reading S2301 as "$\gamma=1+\epsilon$ gives $n^2/(\epsilon L)$" is wrong at $T$.

To reach $n^{2+\epsilon}$ along a chain the rank must fall by a fraction $(2+\epsilon)\frac{\ln n}n$ per step on average, that is, a block of about $n^{1+\epsilon}\log n$ terms at rank $n^{2+\epsilon}$. The one place where the cap can break: a generator at depth $j$ kills every term fixed by an element of a coset of size $2^j$, so it could kill many clusters at once, and S2300 certifies only one.

Proof: (1) if $g'$ anticommutes with $a\in A$ then $W=(a-g')/\sqrt2$ is a Clifford with $Q_{g'}P_A=2^{-1/2}WP_A$. (3) Expand $\Pi T^{\otimes n}$ in an orthonormal stabilizer basis. (4) The proof of S4455 with $x_0+A_0$ for $A$: translation is a bijective homomorphism of the group of forms, and the union bound there already runs over all stabilizer states.

The barrier in (4) is for lists: its lists need not span $T^{\otimes n}$.

## Evidence

`attacks/round40-conditioning/M02-note.md`, Section 5, Theorem 5.1, and Section 8.

## History

- 2026-10-31 created in round 40 by agent M02.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U04.md`): Correct. The anticommuting identity, kernel count, certificate step and translated union bound all rechecked. $W$ is Clifford, $WaW=-g'$. Threshold rechecked for real $t$ at $n=1,\dots,5$ and in general with the 2.4 repair. |
