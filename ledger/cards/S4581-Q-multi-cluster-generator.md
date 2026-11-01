---
id: S4581
aliases: [S4581]
kind: question
title: Q - does a list capturing T^n have a signed Pauli fixing n^(1+eps) terms at constant mass cost
status: stated
priority: high
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4552, S4554, S4555]
assumes: []
concludes: []
related: [S0023, S2300, S2301]
proofs: []
referees: []
superseded_by:
tags: [question, chain, lower-bound]
lean:
statement_sha: 094fb0d288b36b99
---

## Statement

With the notation of S4552: is there $\epsilon>0$ such that for all large $n$, every list of $t\le n^{2+\epsilon}$ stabilizer states with span $V$ and $\pi=\|P_VT^{\otimes n}\|^2\ge\frac12$ has a signed Pauli $g\ne I$ that fixes at least $n^{1+\epsilon}$ terms of the list, with $\|P_{Q_gV}Q_gT^{\otimes n}\|^2\ge2^{-O(1)}\pi$?

## Description

The chain of S4552 has at most $n$ steps and a block of about $n/L$ terms per step, so it stops at $n^2/L$ (S4554). To reach $n^{2+\epsilon}$ the block must grow to $n^{1+\epsilon}$, up to logarithms. S2300 certifies one cluster per generator, but a generator at depth $j$ kills every term fixed by an element of a coset of size $2^j$, so it could kill many clusters at once. That needs linear dependencies among cluster representatives, and it meets a sign obstruction: three elements with product $I$ cannot all be negated.

The hypothesis on the target must enter. S4555 gives lists in which every signed Pauli fixes $O(n+\log t)$ terms, and S4554(4) gives lists with no stabilizer state orthogonal to all of them. Neither captures $T^{\otimes n}$. To iterate, the same is needed for lists inside a stabilizer code.

## Evidence

`attacks/round40-conditioning/M02-report.md`, section Next step.

## History

- 2026-10-31 created in round 40 by the coordinator from the next step of line M02.
