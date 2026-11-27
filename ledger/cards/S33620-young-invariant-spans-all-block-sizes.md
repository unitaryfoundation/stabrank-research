---
id: S33620
aliases: [S33620]
kind: theorem
title: a span of stabilizer states invariant under prod Sym(B_i), |B_i| >= 3, has dim >= dim of its invariant part + sum over non-invariant blocks of delta(|B_i|), delta = 2,2,4,m-1 for m = 3,4,5,>=6; on the other blocks all terms are invariant
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S1663, S1664]
related: [S33343, S0343, S0318, S0319, S33622]
proofs: [attacks/round52-first-rungs/33-span-symmetrisation.md]
referees: [attacks/round52-first-rungs/38-referee-33.md]
superseded_by:
tags: [W-state, symmetry, representation-theory, lower-bound]
lean:
statement_sha: 93341b0e2377dd35
---

## Statement

Let $V$ be the span of a set $T$ of stabilizer states on $n$ qubits, invariant under $Y=\prod_i\mathrm{Sym}(B_i)$ acting by coordinate permutations, with disjoint blocks $|B_i|\ge3$. Let $N$ be the set of $i$ such that some vector of $V$ is not $\mathrm{Sym}(B_i)$-invariant, and $\delta(3)=\delta(4)=2$, $\delta(m)=m-1$ for $m\ge5$. Then (a) for $i\notin N$ every $s\in T$ is $\mathrm{Sym}(B_i)$-invariant; (b) $\dim V\ge\dim V^Y+\sum_{i\in N}\delta(|B_i|)$; (c) if $V$ contains $W_a\otimes W_b$ with $a\ge1$ and all $B_i$ among the last $b$ coordinates, then every $i$ with $|B_i|\ge6$ lies in $N$ and $|T|\ge1+\sum_{i\in N}\delta(|B_i|)\ge1+\sum_{|B_i|\ge6}(|B_i|-1)$.

## Description

Sharpens S33343 (line 17) and removes its external input. The permutation module $\mathbb C^{\mathbb F_2^m}$ is a sum of modules on $w$-subsets, so by Young's rule only two-row irreducibles $(m-j,j)$ occur, of dimension $\binom mj-\binom m{j-1}$. The least nontrivial one has dimension $2,2,4,m-1$ for $m=3,4,5,\ge6$, and the sign never occurs. Irreducible $Y$-constituents are outer tensor products; a constituent that is nontrivial on a set $J$ of blocks has dimension $\ge\prod_J\delta\ge\sum_J\delta$. A block on which every constituent is trivial makes every term invariant there, and for blocks of size $\ge6$ that contradicts the 4-periodicity of invariant stabilizer states ([[S1664]](b)), since $[\,|x_B|=1\,]$ is not periodic. The target spans a trivial constituent, which is the $+1$ the referee of line 17 noted.

Reading: R1 holds for $Y$-invariant spans with $\sum_{i\in N}\delta(|B_i|)\ge(\frac12+\varepsilon)b$. Per coordinate a non-invariant block costs $\frac23,\frac12,\frac45,\frac{m-1}m$. What remains is the invariant-term case (a) on blocks of size $3$–$5$, which contains the block constructions of [[S0319]]; for odd sizes it reduces to a pencil rank, see S33622. Not in conflict with [[S0343]], which concerns averaged terms; here the terms stay stabilizer states.

## Evidence

`attacks/round52-first-rungs/33-span-symmetrisation.md`, Lemma 33.1a and Theorem 33.1.

## History

- 2026-11-22 created in round 52 by line 33.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/38-referee-33.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
