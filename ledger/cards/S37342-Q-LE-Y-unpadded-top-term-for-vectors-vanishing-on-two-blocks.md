---
id: S37342
aliases: [S37342]
kind: question
title: Q-LE_Y - does every vector vanishing on Y_B1 and Y_B2 have an optimal decomposition with a top term that no shared block-Pauli sub-sum pads at either block of projection at least two
status: stated
priority: parked
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001]
assumes: []
concludes: []
related: [S37062, S37105, S37106, S37343, S37344, S37061, S1125]
proofs: []
referees: []
superseded_by:
tags: [padding, Pauli, structure, W-state, second-layer]
lean:
statement_sha: 0ad69354c1b5afd8
---

## Statement

Let $B_1,B_2$ be disjoint coordinate sets and $\phi\ne0$ with $\phi(x)=0$ whenever $|x_{B_1}|\ge2$ or $|x_{B_2}|\ge2$. Is there a set $T$ of $\chi(\phi)$ pairwise non-proportional stabilizer states with nonzero coefficients $c_u$, $\sum_Tc_uu=\phi$, and $t\in T$ with $\dim A_t=\max_T\dim A_u$, such that for each $i\in\{1,2\}$ with $\dim\pi_{B_i}(A_t)\ge2$ there is no $P\subseteq T\setminus\{t\}$ for which $c_tt+\sum_Pc_uu$ vanishes on $A_t$ and some Hermitian Pauli whose $X$-part has at least two ones in $B_i$ fixes $t$ and every $u\in P$?

## Description

The all-vector form of S37105 that survives the petal obstruction: LE (S37062) implies it, it implies S37105 at $\phi=W_a\otimes W_b$ (S37343), and the mechanism of S37061 cannot refute it, because a shared block Pauli fixing a whole decomposition of a vector vanishing on $Y_B$ forces block projection $1$ (S37344). A counterexample must be a vanishing vector whose every optimal decomposition pads a top term of block projection $\ge2$ by a proper shared-Pauli sub-sum. Not a restatement of S1125: all vectors vanishing on two blocks, no size hypothesis, no lower bound on any rank implies it.

## Evidence

`attacks/round56-milestone/03-canonical-choice.md`, Sections 1.5 and 2.

## History

- 2026-11-23 created in round 56 by line 03.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
