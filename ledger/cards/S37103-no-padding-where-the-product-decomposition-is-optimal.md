---
id: S37103
aliases: [S37103]
kind: proposition
title: no padding where the product decomposition is optimal - if gamma(a,b) = ceil(a/2) ceil(b/2), every profile-minimal optimal decomposition of W_a x W_b is an exact partition of the grid into flats of dimension at most 2
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round55-beyond-linear
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S36476, S36822, S0339, S0318, S0321, S0372, S0323, S37101, S37102, S36990]
proofs: [attacks/round55-beyond-linear/19-LNP0-adversary.md]
referees: [attacks/round55-beyond-linear/21-referee-19.md]
superseded_by:
tags: [padding, W-state, product, exact-values, second-layer]
lean:
statement_sha: f7bcac31aa8ce2e7
---

## Statement

Let $a,b\ge1$, $\gamma(a,b)=\chi(W_a\otimes W_b)$, and suppose $\gamma(a,b)=\lceil a/2\rceil\lceil b/2\rceil$. Let $T$ be a set of $\gamma(a,b)$ pairwise non-proportional stabilizer states with nonzero coefficients $c_u$ summing to $W_a\otimes W_b$ whose vector $(n_D)_D$, $n_D=\#\{u\in T:\dim A_u=D\}$, read from the largest $D$ down, is lexicographically minimal among all such sets. Then every $u\in T$ has $\dim A_u\le2$, the supports $A_u$ are pairwise disjoint, and their union is $\{e_i+e_j:i\in B_1,\ j\in B_2\}$. In particular, for every $t\in T$ and every $P\subseteq T\setminus\{t\}$, $c_tt+\sum_{u\in P}c_uu$ does not vanish on $A_t$.

## Description

Proof: the product decomposition (pairs in each block, a singleton if the block is odd) is optimal by hypothesis, has dimensions $\le2$, covers each grid point once and has at most one term of dimension 0; so $T$ has no term of dimension $\ge3$, and a lexicographically smaller or equal profile with the same number of terms has capacity $4n_2+2n_1+n_0\le ab$. Covering the $ab$ grid points once each and every non-grid point of the union twice forces equality: no junk, no overlap. Reading: a counterexample to NP (S36476) or NP-B (S36822) at $(a,b)$ needs $\gamma(a,b)<\lceil a/2\rceil\lceil b/2\rceil$, a decomposition beating the product; at even shapes that is the failure of S0339 at that cell. This locates counterexamples; it is not a route (the hypothesis is far stronger than any conclusion of the descents). Small cells: $\gamma\le4$ cells such as $(3,3)$ (S0321), $(3,4)$, $(4,4)$ (S0372) are excluded by S36990; $(3,5)$, $(3,6)$ with $\gamma=5$ (S0323) beat the product and are undecided. For even $a,b\ge6$ the padding of S37101 with every term of dimension $\le2$ is excluded unconditionally: it would need $|T|\ge5+(ab-12)/4>ab/4$.

## Evidence

`attacks/round55-beyond-linear/19-LNP0-adversary.md`, Section 1.4 (Proposition 4).

## History

- 2026-11-23 created in round 55 by line 19 (LNP0 adversary).
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/21-referee-19.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
