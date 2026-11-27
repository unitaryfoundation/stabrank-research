---
id: S33771
aliases: [S33771]
kind: proposition
title: the relative symmetrisation route (near-optimal decompositions replaced at cost o(b) by Young-invariant spans with blocks of size >= M covering beta b) forces lambda(3) >= beta(1 - 1/M); it is stronger than R1 and false when beta(1 - 1/M) > 5/6
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0350, S33620]
related: [S33343, S33626, S0343, S1647]
proofs: [attacks/round52-first-rungs/38-referee-33.md]
referees: []
superseded_by:
tags: [W-state, symmetry, route-record, lower-bound]
lean:
statement_sha: 19146c3e31ddd663
---

## Statement

Let $\psi_{3,b}=W_3\otimes W_b$ with $W_b$ on $R$, $|R|=b$, and $\gamma(3,b)=\chi(\psi_{3,b})$. Let $0<\beta\le1$ and $M\ge6$. Suppose there is $g(b)=o(b)$ such that for all large $b$, some optimal decomposition of $\psi_{3,b}$ can be replaced by a set $T'$ of at most $\gamma(3,b)+g(b)$ stabilizer states with $\psi_{3,b}\in\mathrm{span}\,T'$, where $\mathrm{span}\,T'$ is invariant under $\prod_i\mathrm{Sym}(B_i)$ for disjoint $B_i\subseteq R$ and the blocks with $|B_i|\ge M$ cover at least $\beta b$ points of $R$. Then $\lambda(3)\ge\beta(1-\frac1M)$. Hence for $M=6$, $\beta>\frac35$ the hypothesis implies $\lambda(3)>\frac12$, and for $\beta(1-\frac1M)>\frac56$ the hypothesis is false.

## Description

The proof is one line. The span is also invariant under the sub-product over the blocks with $|B_i|\ge6$, and [[S33620]](c) for that sub-product gives $|T'|\ge1+\sum_{|B_i|\ge6}(|B_i|-1)$. Moreover $|B_i|-1\ge(1-\frac1M)|B_i|$ when $|B_i|\ge M$. So $\gamma(3,b)+g(b)\ge\beta(1-\frac1M)b$. Divide by $b$ and use $\lambda(3)=\lim_b\gamma(3,b)/b$ ([[S0350]]). Falsity follows from $\lambda(3)\le\frac56$ ([[S0350]]).

Route record for round 52, line 33. The brief's route (A) is relative: every near-optimal decomposition is replaced at cost $o(b)$. Its hypothesis contains the one above, so (A) implies R1 and is no weakening of it. But (A) is not equivalent to R1. It forces $\lambda(3)\ge\frac56\beta$, which R1 does not give. It is false whenever $\lambda(3)<\beta(1-\frac1M)$, and it is refuted outright for $\beta=1$, $M\ge7$. Proposition 33.6 of the route file proves an equivalence with R1 only for an absolute threshold $(\frac12+\varepsilon)b$ on the number of terms, where the converse holds vacuously. Not in conflict with [[S0343]]: no term is averaged.

## Evidence

`attacks/round52-first-rungs/38-referee-33.md`, Section 1.8 (proof in the first two bullets); `attacks/round52-first-rungs/33-span-symmetrisation.md`, Proposition 33.6.

## History

- 2026-11-22 created in round 52 by referee line 38 (check of line 33).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
