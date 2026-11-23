---
id: S35824
aliases: [S35824]
kind: conjecture
title: BM, bounded-multiplicity alignment - a term of a vanishing combination whose X-weight-3 signed stabilizers are each shared by at most r other terms has vanishing faces of dimension at most C_r K^(1 - delta)
status: refuted
priority: high
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001]
assumes: []
concludes: []
related: [S35822, S35825, S35823, S1125, S35660, S35661]
proofs: []
referees: []
superseded_by:
tags: [cancellation, alignment, uncertainty, second-layer, open]
lean:
statement_sha: f52bb0ba436fd44d
---

## Statement

There are $\delta>0$ and constants $C_r$ ($r=0,1,2,\dots$) such that the following holds. Let $T$ be a finite set of $K\ge2$ stabilizer states on $n$ qubits, $t\in T$, $\phi=\sum_{u\in T}c_uu$ with $c_t\ne0$, and $W\subseteq\mathrm{supp}\,t$ an affine subspace of codimension at most $3$ in $\mathrm{supp}\,t$ with $\phi(x)=0$ for all $x\in W$. If every Hermitian Pauli operator $Q$ whose $X$-part has Hamming weight at least $3$ and which satisfies $Qt=t$ satisfies $|\{u\in T:Qu=u\}|\le r+1$, then $\dim W\le C_rK^{1-\delta}$.

## Description

The case $r=0$ holds with exponent $\frac12+o(1)$ ([[S35822]]). For $r\ge1$ the hypothesis allows partners aligned with $t$, but no Pauli shared by more than $r+2$ terms. Calibration: staircases of length $L\ge r+4$ violate the hypothesis (a signed stabilizer of the big term with $X$-part in the span of the first three steps stabilizes the whole tail) and shorter ones satisfy the conclusion (cut form of [[S35660]]); spread decompositions $\mathbf 1_{\mathbb F_2^d}=\sum_j\mathbf 1_{U_j}-2^{d/2}\delta_0$ have multiplicity one but $K\approx2^{d/2}$. A counterexample needs polynomially many pieces each aligned with $t$ along a subspace of dimension $\gtrsim\log K$ (pieces with $O(1)$-dimensional invariances are handled by [[S35822]], remark (iii) of the route file), arranged so that no Pauli is shared by more than $r+2$ terms: concentrated after the Fourier transform, partial before it.

Not a restatement of a Dicke target: local (one support, one flat), any vanishing combination, no global size. Consequences: [[S35825]].

## Evidence

`attacks/round54-second-layer/02-exact-cancellation.md`, Section 1.9 and Section 2.

## History

- 2026-11-22 created in round 54 by line 02.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refuted: see S35970.
