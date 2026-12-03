---
id: S45741
aliases: [S45741]
kind: theorem
title: BWX holds with A = 1 and C = log 4 / log(3/2) = 3.419 on tensor products of stabilizer and two-term Barnes-Wall vectors, so tensor powers of such vectors cannot show C* > 3.419
status: proved
priority: high
date: 2026-12-03
round: attacks/auto-S45660-second-shell
uses: [S45740, S2301]
related: [S45100, S45660, S45661]
proofs: [attacks/auto-S45660-second-shell/README.md#02-the-vector-b0-and-the-cap-for-two-term-products]
referees: []
superseded_by:
tags: [extent, lattice]
lean:
statement_sha: 9de0e00c9a158370
---

## Statement

With the notation of [[S45740]], let $b=b_1\otimes\cdots\otimes b_m\ne0$ where each $b_j\in L_{n_j}$ is a stabilizer vector or a two-term vector. Then $\xi(b)\le\|b\|^{2C_2}$ with $C_2=\log4/\log(3/2)=3.4190\ldots$.

## Description

**Proof** (`README.md#02`).
- Extent is submultiplicative under tensor products.
- By [[S45740]] each factor either has $\|b_j\|^2=1$ and $\xi(b_j)=1$, or has $\|b_j\|^2\ge3/2$ and $\xi(b_j)\le4\le\|b_j\|^{2C_2}$.

**BWX on a class.** This proves BWX ([[S45100]]) on the class of products of stabilizer and two-term vectors, with $A=1$.

**Consequence for the exponent.** The floor method of [[S45661]] uses tensor powers of one short lattice vector. On two-term vectors it cannot show more than $C^*\ge3.419$ for the least exponent of [[S45660]]. Showing $C^*>4$, which would close the Barnes–Wall route to EXT_3 and to the goal S43105, needs lattice vectors that are not products of two-term vectors. Whether $3.419$ is attained depends on whether the stabilizer fidelity of $b_0=|0000\rangle-|{+}{+}{+}{+}\rangle$ is multiplicative under tensor powers, which is open (`README.md#04`).

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45100, run 58).
