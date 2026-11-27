---
id: S36822
aliases: [S36822]
kind: conjecture
title: Conj NP-B-poly - in profile-minimal optimal decompositions of W_a x W_b a top term with block projection at least max(p*, r^A) is not padded by r or fewer terms that share a block-directed Pauli with it
status: stated
priority: parked
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001]
assumes: []
concludes: []
related: [S36476, S36474, S36473, S36821, S36823, S33801, S1125]
proofs: []
referees: []
superseded_by:
tags: [W-state, product, padding, structure, second-layer, polynomial]
lean:
statement_sha: bc3f73fb383398ca
---

## Statement

Let $\gamma(a,b)=\chi(W_a\otimes W_b)$. There are real numbers $A\ge1$ and $p_*\ge1$ such that the following holds for all integers $a,b\ge1$ and $r_0\ge1$. Let $T$ be a set of $\gamma(a,b)$ pairwise non-proportional stabilizer states with $\sum_{u\in T}c_uu=W_a\otimes W_b$, chosen so that the vector $(n_D)_D$, $n_D=\#\{u\in T:\dim A_u=D\}$, read from the largest $D$ down, is lexicographically minimal among all such sets. Let $t\in T$ have $\dim A_t$ maximal in $T$, and let $B$ be one of the two blocks with $\dim\pi_B(A_t)\ge\max(p_*,r_0^A)$. Then there is no $P\subseteq T\setminus\{t\}$ with $|P|\le r_0$ such that $c_tt+\sum_{u\in P}c_uu$ vanishes on $A_t$ and some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $t$ and every $u\in P$.

## Description

The quantitative form of NP (S36476) that the polynomial gap trichotomy S36821 needs. It is weaker than NP with threshold $p_0(r_0)\le\max(p_*,r_0^A)$: only paddings of type (B) are excluded, those that share a block-directed Pauli. Consequence: it implies S1125 by S36823, with $\epsilon<\min(\frac17,\frac1{A+1})$.

Evidence. At layer 1 the analogue holds polynomially, for all paddings and without profile-minimality: in an optimal decomposition of $W_m$ a padded term has dimension $\le12\sqrt{4r_0\log_2(8r_0)}$ (S33801 plus S2303(2); referee 06, fix F3 of round 55, NORM-BASED), a threshold $r_0^{1/2+o(1)}$. Paddings with $r_0=3$, arbitrary block projection and a shared block Pauli exist as local configurations (S36474(d)), so the statement is global: only optimality and profile-minimality can exclude them.

Not a restatement. A shared-Pauli padding by $r$ terms is a move ($|T|\ge r+1+\gamma'$) and a re-basing of size $\ge|T|$ (S36474(b)), so no lower bound on $\gamma$ contradicts it. With no size hypothesis and all shapes allowed, no lower bound implies it, not even vacuously. It is vacuous only where top terms have bounded block projection, and there block reach already gives $\gamma\ge c\,ab$. Not known to follow from S1125 or S0338.

## Evidence

`attacks/round55-beyond-linear/11-polynomial-gap.md`, Section 1.4.

## History

- 2026-11-22 created in round 55 by line 11.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
