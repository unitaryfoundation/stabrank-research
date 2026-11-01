---
id: S4546
aliases: [S4546]
kind: proposition
title: Heavy-letter elimination - a product of non-stabilizer factors needs s >= product of A_j/(A_j - 1) strings, so (6/5)^n product stabilizer states for a power of a magic state
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001]
assumes: []
concludes: []
related: [S4498, S4544, S0023]
proofs: [attacks/round40-conditioning/M01-note.md]
referees: [attacks/round40-conditioning/referee-U02.md]
superseded_by:
tags: [exact, product-states, subclass, magic-state, round40]
lean:
statement_sha: 101c6461fe4ddd32
---

## Statement

Let $\psi=\bigotimes_{j\le N}\psi_j$ with no $\psi_j$ proportional to a stabilizer state. If $\psi$ is a linear combination of $s$ products $\bigotimes_jw_j$ of stabilizer states, with $A_j$ distinct letters at block $j$ up to scalars, then $A_j\ge2$ for all $j$ and
$$s\ge\prod_{j\le N}\frac{A_j}{A_j-1}\ge\exp\Big(\sum_{j\le N}\frac1{A_j}\Big).$$
In particular, if $|\phi\rangle$ is a non-stabilizer qubit state, $|\phi\rangle^{\otimes n}$ is not a combination of fewer than $(6/5)^n$ products of one-qubit stabilizer states, and fewer than $(4/3)^n$ if only four one-qubit stabilizer states occur.

## Description

The target form of the elimination in S4498(3), which treats $\delta_0$ with phases. Proof: if $\ell$ is a most frequent letter at block $N$, pick $\eta\perp\ell$ with $\langle\eta,\psi_N\rangle\ne0$, and apply $\langle\eta|$ on that block. This removes at least a fraction $1/A_N$ of the strings and leaves $\bigotimes_{j<N}\psi_j$ up to a nonzero scalar. So $T^{\otimes n}$ with any block structure and $N$ blocks has $s\ge e^{N/A}$ if all blocks have at most $A$ letters. A polynomial-length decomposition must have many letters on some blocks: $\sum_j1/A_j\le\ln s$. It is exact only. The robust analogue is S4544, with $\sqrt n$ in the exponent.

Offered to line M02, since it uses that projecting a block of $T^{\otimes n}$ returns $T^{\otimes(n-b)}$.

## Evidence

`attacks/round40-conditioning/M01-note.md`, Section 5 (Prop 5.3).

## History

- 2026-10-31 created in round 40 by agent M01.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U02.md`): Correct. Applying the functional $\eta$ removes the heavy letter and keeps $\bigotimes_{j<N}\psi_j$. Induction goes the right way, as $A/(A-1)$ falls in $A$ and $A_j'\le A_j$. Six rays give $(6/5)^n$, four give $(4/3)^n$. |
