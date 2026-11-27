---
id: S36476
aliases: [S36476]
kind: conjecture
title: Conj NP no bounded padding - in profile-minimal optimal decompositions of W_a x W_b a top term of large block projection is not cancelled on its support by boundedly many other terms
status: stated
priority: parked
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001]
assumes: []
concludes: []
related: [S36474, S36473, S36477, S33801, S36331]
proofs: []
referees: []
superseded_by:
tags: [W-state, product, padding, structure, second-layer]
lean:
statement_sha: 875a2310b054dbae
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$. For every integer $r_0\ge1$ there is $p_0$ such that the following holds for all $a,b\ge1$. Let $T$ be a set of $\gamma(a,b)$ pairwise non-proportional stabilizer states with $\sum_{u\in T}c_uu=W_a\otimes W_b$, chosen so that the vector $(n_D)_D$, $n_D=\#\{u\in T:\dim A_u=D\}$, read from the largest $D$ down, is lexicographically minimal among all such sets. If $t\in T$ has $\dim A_t$ maximal in $T$ and $\dim\pi_{B}(A_t)\ge p_0$ for one of the two blocks $B$, then there is no $P\subseteq T\setminus\{t\}$ with $|P|\le r_0$ such that $c_tt+\sum_{u\in P}c_uu$ vanishes on $A_t$.

## Description

Excludes case (B) of the gap trichotomy S36473. Known: $|P|\ge3$ always and $\sum_{u\in P}e_u\ge|P|+2$ (S36474); paddings exist as local configurations (S36474), so NP is a genuinely global statement. At layer 1 the analogue holds for all optimal decompositions of $W_m$, since a padding gives a Pauli of $X$-weight $\ge2$ fixing three terms (S33801). There is no size hypothesis on $T$, so NP is not implied, even vacuously, by any lower bound on $\gamma$. If NP fails, the next object is the padding web (chains of re-basings, S36474), where the cluster move S36330 is the natural tool.

## Evidence

`attacks/round55-beyond-linear/01-unbounded-rate.md`, Sections 1.6 and 2.

## History

- 2026-11-22 created in round 55 by line 01.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
