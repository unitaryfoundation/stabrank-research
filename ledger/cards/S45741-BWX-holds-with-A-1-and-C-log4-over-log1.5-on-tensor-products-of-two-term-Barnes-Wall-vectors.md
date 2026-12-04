---
id: S45741
aliases: [S45741]
kind: theorem
title: BWX holds with A = 1 and C = log 4 / log(3/2) = 3.419 on tensor products of stabilizer and two-term Barnes-Wall vectors, so tensor powers of such vectors cannot show C* > 3.419
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S45660-second-shell
uses: [S45740, S2301]
related: [S45100, S45660, S45661, S45743]
proofs: [attacks/auto-S45660-second-shell/README.md#02-the-vector-b0-and-the-cap-for-two-term-products]
referees: [attacks/auto-S45660-second-shell/referees.md#04-referee-s45741]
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
- $b\ne0$ excludes $\|b_j\|^2=0$. By [[S45740]] (parts 1, 2, 4), each factor either has $\|b_j\|^2=1$ and $\xi(b_j)=1$, or has $\|b_j\|^2\ge3/2$ and $\xi(b_j)\le4=(3/2)^{C_2}\le\|b_j\|^{2C_2}$. The lattice enters only through this norm gap.

**BWX on a class.** This proves BWX ([[S45100]]) on the class of products of stabilizer and two-term vectors, with $A=1$.

**Consequence for the exponent.** The floor method of [[S45661]] uses tensor powers of one short lattice vector. On two-term vectors it cannot show more than $C^*\ge3.419$ for the least exponent of [[S45660]]. Lattice vectors that are not products of two-term vectors are needed to show $C^*>4$, which would close the S45103 route to EXT_3, or $C^*>4.2635$, which would close the S45103 route to the goal S43105. (S45102 still gives S41800 for any finite $C$.) The cap is attained: tensor powers of $b_0=|0000\rangle-|{+}{+}{+}{+}\rangle$ give $C^*\ge3.419$ ([[S45743]], via the fidelity multiplicativity of S43191).

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45100, run 58).
- 2026-12-03 refereed by a fresh-context referee (`04-referee-S45741.md`): Correct. Required fixes, both in the Description: C* > 4 closes only the S45103 route to EXT_3, and S43105 needs C* > 4.2635; multiplicativity for b_0 is sufficient for the value 3.419, not necessary. Both applied, along with the optional fixes (b ≠ 0, the parts of S45740 cited, the lattice entering only through the norm gap). Status refereed.
- 2026-12-03 run 59: the Description now says the cap is attained (S45743, from S43191). The Statement is unchanged.
