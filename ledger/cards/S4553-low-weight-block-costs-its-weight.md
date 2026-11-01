---
id: S4553
aliases: [S4553]
kind: proposition
title: A block fixed by a Pauli of weight w costs exactly w qubits - chi(T^(n-w)) <= t - q
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S2300]
assumes: []
concludes: []
related: [S0005, S0010, S0011, S0018, S4550, S4552]
proofs: [attacks/round40-conditioning/M02-note.md]
referees: [attacks/round40-conditioning/referee-U03.md]
superseded_by:
tags: [T-state, self-reduction, block-elimination, round40]
lean:
statement_sha: a4c24f85bd5438ad
---

## Statement

Let $1\le w<n$ and $T^{\otimes n}=\sum_{i\le t}c_is_i$ with stabilizer states $s_i$. If a signed Pauli $g$ of weight $w$ has $gs_i=s_i$ for $q$ of the indices, then $\chi(T^{\otimes(n-w)})\le t-q$.

## Description

The exact form of the self-reducibility of $T$: contract the support of $g$ with a stabilizer state $b$ in the $-1$ eigenspace of $g$ having $\langle b,T^{\otimes w}\rangle\ne0$. The child is $T^{\otimes(n-w)}$ itself and the $q$ terms die. So a bounded-weight block costs a bounded number of qubits with no other loss. Yet a recursion of this form, with blocks of the size that S2300 guarantees, gives only $tL\gtrsim n^2/(8w)$: see S4554.

Corollaries from exact values: by S0011 no term of a six-term decomposition of $T^{\otimes6}$ has a pure qubit; by S0010 at most two terms of such a decomposition share a weight-two stabilizer.

## Evidence

`attacks/round40-conditioning/M02-note.md`, Section 4, Proposition 4.1.

## History

- 2026-10-31 created in round 40 by agent M02.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U03.md`): Correct. Contraction with a stabilizer $b$ in the $-1$ eigenspace of $g$ on its support kills the $q$ terms and leaves $T^{\otimes(n-w)}$ with nonzero scalar. Tight at $g=Z_n$ on $|0\rangle,|1\rangle$ splitting. |
