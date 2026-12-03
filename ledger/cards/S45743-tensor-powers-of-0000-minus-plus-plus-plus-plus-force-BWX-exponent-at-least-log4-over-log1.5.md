---
id: S45743
aliases: [S45743]
kind: theorem
title: tensor powers of b_0 = |0000> - |++++> lie in L_4m with squared norm (3/2)^m and extent 4^m, so the BWX exponent satisfies C >= log 4 / log(3/2) = 3.419, sharp for products of two-term vectors
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S45660-second-shell
uses: [S45101, S45740, S45661, S43191, S2301]
related: [S45100, S45741, S45660, S45103, S43110, S43105]
proofs: [attacks/auto-S45660-second-shell/README.md#05-the-floor-c3419-run-59]
referees: [attacks/auto-S45660-second-shell/referees.md#05-referee-s45743]
superseded_by:
tags: [extent, lattice]
lean:
statement_sha: 529ba30cfa0d5edb
---

## Statement

Let $L_n$ be the Barnes–Wall lattice of [[S45101]], $\xi$ the stabilizer extent of [[S2301]] and $b_0=|0000\rangle-|{+}{+}{+}{+}\rangle$. For every $m\ge1$: $b_0^{\otimes m}\in L_{4m}$, $\|b_0^{\otimes m}\|^2=(3/2)^m$ and $\xi(b_0^{\otimes m})=4^m$. Consequently, if there are $A\ge1$ and $C\ge1$ with $\xi(b)\le A\|b\|^{2C}$ for every $n$ and every nonzero $b\in L_n$ (BWX, [[S45100]]), then $C\ge\log4/\log(3/2)=3.4190\ldots$.

## Description

**Proof** (`README.md#05`).
- $b_0\in L_4$ with $\|b_0\|^2=3/2$ and $\xi(b_0)\le4$ ([[S45740]]).
- Tensor closure of the lattice is in the proof of [[S45661]].
- The lower bound $\xi(b_0^{\otimes m})\ge(8/3)^m(3/2)^m=4^m$ is [[S43191]] part 2. It rests on fidelity being multiplicative on rank-2 products, from the stabilizer-alignment theorem of Bravyi et al., arXiv:1808.00128.

**Meaning.**
- It raises the floor of [[S45661]] from $3.159$ to $3.419$.
- With [[S45741]], this is the largest floor that tensor products of stabilizer and two-term vectors can give.
- The windows left for the Barnes–Wall route through [[S45103]] are $[3.419,4]$ for EXT_3 ([[S43110]]) and $[3.419,4.2635]$ for [[S43105]]. The value $4.2635$ is $1+3.2635$: S45103 gives rank-extent degree $C-1$, and $3.2635$ is the extent-degree threshold for $0.07$ in `attacks/auto-S43105-degree-thresholds` (only the integer case is carded, as EXT_3).

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45100, run 59; added to PR 174).
- 2026-12-03 refereed by a fresh-context referee (`05-referee-S45743.md`): Correct, no required fixes. Checked by hand: $b_0$ is the $w$ of S43191 with matching normalisation, the bounds $4^m$, membership and norm, the limiting argument, the extent convention of S2301, and the windows. Optional fixes applied: the source of $4.2635$ is stated, and the README's class is now products of stabilizer and two-term lattice vectors. Status refereed.
