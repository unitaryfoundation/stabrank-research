---
id: S33343
aliases: [S33343]
kind: theorem
title: a decomposition of W_a (x) W_b whose span is invariant under prod Sym(B_i) on the W_b side has at least sum over blocks of size >= 6 of (|B_i| - 1) terms; optimal spans of psi_{3,b} are not S_b-invariant or unique for large b
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0350, S1663, S1664]
related: [S0319, S0318, S0380, S0368, S33342]
proofs: [attacks/round52-first-rungs/17-fresh-attack-R1.md]
referees: [attacks/round52-first-rungs/27-referee-17.md]
superseded_by:
tags: [W-state, symmetry, representation-theory, lower-bound]
lean:
statement_sha: 0218a381b8b4fade
---

## Statement

Let $a\ge1$, let $T$ be a decomposition of $W_a\otimes W_b$ into stabilizer states on $a+b$ qubits with span $V$, and let $B_1,\dots,B_k$ be disjoint sets of the last $b$ coordinates. If $V$ is invariant under ${\rm Sym}(B_1)\times\dots\times{\rm Sym}(B_k)$ acting by coordinate permutations, then $|T|\ge\dim V\ge\sum_{i:|B_i|\ge6}(|B_i|-1)$. In particular, if $b\ge6$ and $|T|\le b-2$, then $V$ is not ${\rm Sym}(b)$-invariant, and $W_a\otimes W_b$ lies in at least two distinct spans of $|T|$ stabilizer states.

## Description

Representation theory of $S_b$ on the span, with no projection of individual terms. Input: the classical fact that for $n\ge5$ every irreducible representation of $S_n$ of dimension below $n-1$ is one-dimensional (stated, not proved, in the route file). Suppose every irreducible constituent of $V$ is one-dimensional on a block $B$ with $|B|\ge6$. Sign vectors vanish on qubits, so all terms are ${\rm Sym}(B)$-invariant, and [[S1664]](b) puts them, and hence $W_a\otimes W_b$, in $\mathcal S_\Delta$ ([[S1663]]). But the $B$-weight profile $[\,|x_B|=1\,]$ is not $4$-periodic. So every large block needs a non-linear constituent of dimension at least $|B|-1$, and products of factors $\ge5$ dominate sums. Consequences: R1 holds in the class of spans with Young symmetry whose blocks of size $\ge6$ cover more than $\frac35$ of the $W_b$ side. With $\lambda(3)\le\frac56$ ([[S0350]]), optimal spans of $\psi_{3,b}$ are not unique for large $b$, unlike the generic spans of [[S0380]]. The threshold $6$ is sharp for the method: ${\rm Sym}(3)$-invariant stabilizer states span $W_3$ ([[S0318]]), which is where the block constructions [[S0319]] live.

## Evidence

`attacks/round52-first-rungs/17-fresh-attack-R1.md`, Theorems 17.4, 17.4+ and Corollary 17.4'.

## History

- 2026-11-21 created in round 52 by line 17.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/27-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
