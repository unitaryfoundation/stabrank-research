---
id: S4455
aliases: [S4455]
kind: theorem
title: Barrier - stabilizer certificates, hence pure Pauli elimination, cannot prove Q(n) beyond order n^2
status: refereed
priority: high
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4270]
assumes: []
concludes: []
related: [S2301, S4394, S3444]
proofs: [attacks/round39-fullsupport/L01-note.md]
referees: [attacks/round39-fullsupport/referee-T02.md]
superseded_by:
tags: [barrier, full-support, certificate, counting, round39]
lean:
statement_sha: 058f8d787cd8bef4
---

## Statement

Call a stabilizer state $\psi$ on $n$ qubits a certificate for a set $\Phi$ of full-support quadratic phases on $\mathbb F_2^n$ if $\psi(0)\ne0$ and $\langle\psi,\phi\rangle=0$ for all $\phi\in\Phi$. A certificate implies $\delta_0\notin\mathrm{span}\,\Phi$. If $P_1,\dots,P_k$ are commuting signed Paulis, $\Pi=\prod_l\frac{1-P_l}2$, $\Pi\phi=0$ for all $\phi\in\Phi$ and $\Pi\delta_0\ne0$, then $\Pi\delta_0$ is a certificate. For every $n\ge1$ and every real $t\ge\frac23n^2+2n+3$ there is a set of at most $t$ phases on $\mathbb F_2^n$ with no certificate.

## Description

Union bound. For fixed $\psi=\mathbf 1_A\tau$ with $0\in A$, a uniform phase restricts to a uniform form on $A$, whose symmetric matrix is invertible with probability $P_k>0.41$ (exact recurrence $P_k=\frac12P_{k-1}+\frac12(1-2^{1-k})P_{k-2}$), and then the overlap is nonzero. There are at most $2^{n^2/2+3n/2+2}$ stabilizer states.

So a proof of $Q(n)>t$ that, for every $t$-set, finds a commuting Pauli list killing all terms but not $\delta_0$ stops at $\frac23n^2$. That is the same order as the current lower bound. The bad sets need not span $\delta_0$, so this says nothing on $Q(n)$ itself. Passing $n^2$ needs the hypothesis $\delta_0\in\mathrm{span}$, or non-stabilizer certificates. The proof of S4394 is not pure elimination, since its terminal step is near-orthogonality.

## Evidence

`attacks/round39-fullsupport/L01-note.md`, Section 6, Lemmas 6.1, 6.2, Theorem 6.3.

## History

- 2026-10-31 created in round 39 by agent L01.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T02.md`): Minor. Clauses 1-2 and the count are right. The proof's inequality covers integer $t$ only: at $n=1,2,4$ the floor of the threshold fails it. Using $\prod_k(1+2^{-k})<2.4$ repairs every real $t$. |
