---
id: S43901
aliases: [S43901]
kind: theorem
title: capture of T powers by terms of low block entanglement - Clifford images of k stabilizer states of block entanglement at most W (blocks of at most l qubits) capturing 1 - delta^2 of T^n have 2W + 4^(l+1) ln k log2(n+1) >= n log2(4 - 2 sqrt2) + log2(1 - delta^2), superpolynomial k at fixed error for W <= n/10 and 4^l << n/log^4 n, including log-depth 1D and sqrt-log-depth 2D local Clifford circuit outputs
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S4581-block-entanglement-splits
uses: [S0001, S0040, S4550, S43900]
assumes: []
concludes: []
related: [S41800, S4581, S41811, S4544]
proofs: [attacks/auto-S4581-block-entanglement-splits/README.md#02-capture]
referees: [attacks/auto-S4581-block-entanglement-splits/referees.md#02-referee-s43901]
superseded_by:
tags: [T-state, approximate-rank, lower-bound, restricted-model, entanglement, capture, NORM-BASED]
lean:
statement_sha: 15bcede839b3027f
---

## Statement

In the setting of [[S43900]] (a partition of $[n]$ into blocks of at most $\ell$ qubits and the block entanglement $W(s)$), let $C$ be an $n$-qubit Clifford unitary, $s_1,\dots,s_k$ ($k\ge1$) stabilizer states with $W(s_i)\le W$, $V=\mathrm{span}\{Cs_1,\dots,Cs_k\}$ and $0\le\delta<1$. If $\|P_VT^{\otimes n}\|^2\ge1-\delta^2$, then
$$2W+4^{\ell+1}\,\ln k\,\log_2(n+1)\ \ge\ n\log_2(4-2\sqrt2)+\log_2(1-\delta^2).$$
In particular, if $W\le n/10$, $4^{\ell+1}\le n/(\log_2n)^4$, $n\ge64$ and $n\ge120\log_2\frac1{1-\delta^2}$, then $\ln k\ge(\log_2n)^3/60$.

## Description

Proof (`README.md#02-capture`). With $U$ from [[S43900]], $1-\delta^2\le\sum_u|\langle Cu|T^{\otimes n}\rangle|^2\le|U|\cos^{2n}(\pi/8)$, because each $Cu$ is a stabilizer state and $\cos^{2n}(\pi/8)$ bounds the squared overlap of $T^{\otimes n}$ with any stabilizer state ([[S4550]] at $\ell=n$). Insert $|U|\le2^{2W}(n+1)^{4^{\ell+1}\ln k}$ and take logarithms. For the second claim, the right side minus $2W$ is at least $0.02n$, and $\log_2(n+1)\le1.01\log_2n$. NORM-BASED.

Examples (`README.md#02-capture`). A two-qubit gate across a cut raises the entanglement of a stabilizer state by at most 2 bits.
- Terms $C_i|0^n\rangle$ with $C_i$ a depth-$D$ nearest-neighbour Clifford circuit on a line (the gates of one layer on disjoint pairs) have $W\le4D\lceil n/\ell\rceil$. With $\ell=80D$ the bound gives superpolynomially many terms for $D\le c\log n$, for an absolute $c>0$ and $n$ large.
- On an $L\times L$ grid with $a\times a$ blocks and $a\mid L$, $W\le8Dn/a$. With $a=80D$ this covers $D\le c\sqrt{\log n}$. Without $a\mid L$, tile by rectangles of sides at most $a$: then $W\le8Dn/a+16DL+8aD$, and $a=100D$ gives the same conclusion with a smaller $c$ (referee 02, Issue 1).

Each term may come from its own circuit. Block-product terms are the case $W=0$.

What it says. A restricted model of [[S41800]] in which the terms may be entangled, up to $n/10$ ebits in total across the blocks of one partition and arbitrarily inside blocks, yet capture at fixed error needs $n^{\Omega(\log^2n)}$ terms. It does not move [[S41800]]. The general case needs lists in which, for every partition into blocks of at most $\ell$ qubits, some term (depending on the partition) has $W(s)>n/10$, as random stabilizer states do. By [[S43900]], every list without heavy Paulis is such a list, with $W(s)>n/2$.

## Evidence

`attacks/auto-S4581-block-entanglement-splits/README.md#02-capture`.

## History

- 2026-12-02 created by agent E (claim S4581, pull request 125), status proved.
- 2026-12-03 refereed by a fresh-context referee (`referees.md#02-referee-s43901`): Correct with minor fixes. The required fix (the grid example assumed $a\mid L$) was applied in the Description and the README, along with optional wording fixes (absolute $c$, quantifiers in the limits sentence). Status refereed.
