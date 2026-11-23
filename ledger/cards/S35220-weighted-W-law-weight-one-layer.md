---
id: S35220
aliases: [S35220]
kind: theorem
title: weighted W law - a vector supported on the weight-1 layer with m nonzero entries (any nonzero coefficients) has stabilizer rank at least ceil(m/2), so S_1(K) = 2K
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0030, S0031]
assumes: []
concludes: []
related: [S35180, S35222]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: []
superseded_by: S33171
tags: [W-state, lower-bound, support-rank, ladder]
lean:
statement_sha: e9b28e32c82c6baa
---

## Statement

Let $h=\sum_{i\in I}w_i|e_i\rangle\in(\mathbb C^2)^{\otimes n}$ with $w_i\ne0$ for all $i\in I$ and $|I|=m$. Then $\chi(h)\ge\lceil m/2\rceil$. Consequently, the largest support $S_1(K)$ of a nonzero vector supported on $\{x:|x|=1\}$ with $\chi\le K$ equals $2K$.

## Description

This is the W theorem [[S0030]] with arbitrary nonzero weights. Proof: apply the projection-separation lemma [[S0031]] in the computational Lagrangian. For a Pauli $P$ with $X$-part $a\ne0$, restrict two coordinates of $\operatorname{supp}a$ to $0$ (if $|a|\ge2$), or one coordinate and then take the odd part (if $|a|=1$). This kills $Ph$ and leaves a weight-1 vector with at most two points removed, so $g(m)\ge\min(m,1+g(m-2))$. $W_{2K}$ gives equality. It is the layer-1 rung of the support-form ladder and the input of [[S35222]]. Line 04 of round 53 may card the same statement as the layer-1 case; merge if so. The Lean file `lean/Dicke/W/Lower.lean` has a weighted lower bound (`w_weighted_lower`) that may already cover it.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Section 1.2, Theorem 1.3.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S33171 (referee).
