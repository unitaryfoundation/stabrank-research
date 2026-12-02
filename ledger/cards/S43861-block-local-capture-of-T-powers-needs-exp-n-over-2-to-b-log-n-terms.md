---
id: S43861
aliases: [S43861]
kind: theorem
title: block-local capture of T powers - a span of k Clifford images of block-product stabilizer states (one partition, blocks of at most b qubits) capturing 1 - delta^2 of T^n has (2^(b+1)+2) ln k log2(n+1) >= n log2(4 - 2 sqrt2) + log2(1 - delta^2), superpolynomial for b <= log2 n - 3 log2 log2 n
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S41800-block-local-frames
uses: [S0001, S0040, S4550, S43860]
assumes: []
concludes: []
related: [S41800, S4544, S2305, S41811, S0011]
proofs: [attacks/auto-S41800-block-local-frames/README.md#02-block-local-T]
referees: []
superseded_by:
tags: [T-state, approximate-rank, lower-bound, restricted-model, block-product, capture, NORM-BASED]
lean:
statement_sha: 2a6212125d2a0656
---

## Statement

Let $n,b\ge1$, $0\le\delta<1$, let $\mathfrak B$ be a partition of $[n]$ into nonempty blocks of at most $b$ qubits, $C$ an $n$-qubit Clifford unitary, and $\phi_1,\dots,\phi_k$ ($k\ge1$) block-product stabilizer states for $\mathfrak B$ as in [[S43860]]. If $V=\mathrm{span}\{C\phi_1,\dots,C\phi_k\}$ satisfies $\|P_VT^{\otimes n}\|^2\ge1-\delta^2$, then
$$(2^{b+1}+2)\,\ln k\,\log_2(n+1)\ \ge\ n\log_2(4-2\sqrt2)+\log_2(1-\delta^2).$$
In particular, if $n\ge4096$, $n\ge36\log_2\frac1{1-\delta^2}$ and $2^b\le n/(\log_2n)^3$, then $\ln k\ge(\log_2n)^2/16$.

## Description

Proof (`README.md#02-block-local-T`). With $U$ the orthonormal frame of [[S43860]] for $\mathrm{span}\{\phi_i\}$, $1-\delta^2\le\sum_{u\in U}|\langle Cu|T^{\otimes n}\rangle|^2\le|U|\cos^{2n}(\pi/8)$, because each $Cu$ is a stabilizer state and $\cos^{2n}(\pi/8)$ is the stabilizer fidelity of $T^{\otimes n}$ ([[S4550]] at $\ell=n$). Insert $|U|\le(n+1)^{(2^{b+1}+2)\ln k}$ and $1/\cos^2(\pi/8)=4-2\sqrt2$. For the second claim, the right side is at least $0.2n$, $2^{b+1}+2\le3n/(\log_2n)^3$ and $\log_2(n+1)\le1.01\log_2n$. The same computation at capture $2^{-\eta n}$, $\eta<\log_2(4-2\sqrt2)$, gives $(2^{b+1}+2)\ln k\log_2(n+1)\ge(\log_2(4-2\sqrt2)-\eta)n$. NORM-BASED.

What it says. A restricted model of [[S41800]]: all terms are products over one partition into blocks of at most $b$ qubits, up to one global Clifford. It holds every tensor-power construction over blocks of size $b$. At fixed error and fixed $b$ it needs $k\ge\exp(\Omega(n/\log n))$ terms, against $6^{\lceil n/6\rceil}$ from [[S0011]] for $b\ge6$. This improves the capture bound $2^{\Omega(\sqrt n)}$ of [[S4544]] (boundedly many letters per block), and stays superpolynomial up to $b=\log_2n-3\log_2\log_2n$, where a block can carry $n^{\Theta(\log n)}$ letters.

Limits. It does not move [[S41800]]. The proof needs one partition shared by all terms. General lists can have no heavy Pauli ([[S4544]], Limit), a union of two block-local lists with different partitions has no common block, and blocks of $b\ge\log_2n$ qubits give a fraction $1/(2^b+1)\le1/n$.

## Evidence

`attacks/auto-S41800-block-local-frames/README.md#02-block-local-T`.

## History

- 2026-12-02 created by agent E (claim S41800, pull request 124), status proved.
