---
id: S1940
aliases: [S1940]
kind: lemma
title: cell structure of exact 2-covers - pieces are partitioned by their cells, degree at most 2 to the dim, degree-2 pieces split into parallel halves, common cell directions descend
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0820]
related: [S1725, S1721, S0764, S0442]
proofs: [attacks/round30-structure/17-exact-2-covers.md]
referees: [attacks/round36-referee/referee-N101.md]
superseded_by:
tags: [2-cover, flats, integral-rank, shadow, round30]
statement_sha: d24891c80a430aeb
---

## Statement

Let $A_1,\dots,A_K$ be nonempty flats of $\mathbb F_2^n$ with $\sum_l\mathbf 1_{A_l}=2\cdot\mathbf 1_U$, let $G$ be the graph on $[K]$ with an edge $ll'$ when $C_{ll'}=A_l\cap A_{l'}\ne\emptyset$, and $\pi(U)$ the least number of pairwise disjoint flats with union $U$. Then: (i) each $A_l$ is the disjoint union of its cells $C_{ll'}$ ($l'\sim l$), the cells are flats with $\mathrm{dir}\,C_{ll'}=\mathrm{dir}A_l\cap\mathrm{dir}A_{l'}$, and the cells partition $U$; (ii) $\deg_G l\le\min(K-1,2^{\dim A_l})$; (iii) if $\deg l=1$ then $A_l=C_{ll'}\subseteq A_{l'}$, and if $\deg l=2$ the two cells of $A_l$ are the two cosets in $A_l$ of one hyperplane of $\mathrm{dir}A_l$; (iv) if a nonzero $w$ lies in the direction of every cell, every $A_l$ is $\langle w\rangle$-invariant, the cover is the pullback of an exact 2-cover of $\mathbb F_2^n/\langle w\rangle$ with the same $K$ and $G$, and $\rho_2(\mathbf 1_U)$, $\chi_R(\mathbf 1_U)$ and $\pi(U)$ equal those of the quotient union.

## Description

The basic combinatorics behind [[S1725]]. (i) A point of $A_l$ is in $U$, hence on exactly one other piece. (iii) $2^a=2^{c_1}+2^{c_2}$ forces two halves. (iv) Pullback along the quotient map sends flats to flats and stabilizer states to stabilizer states; restriction to a complementary hyperplane gives the reverse inequality. Consequence (route file D3(b)): if every piece has degree $\le2$, each component's cells are cosets of one subspace, and after (iv) the pieces have at most two points, so $\pi(U)\le|U|\le K$. The dual-hyperoval cover ([[S1721]]) attains $\deg=2^{\dim A_l}$, so the neighbour count of a piece is not $O(n)$.

## Evidence

`attacks/round30-structure/17-exact-2-covers.md` Lemma A1 and D3(b).

## History

- 2026-10-10 created in round 30 by route 17.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N101.md`): Correct. Lemma A1 proves (i)-(iv); pullback and restriction to a complementary hyperplane preserve flats, disjointness and unit-entry states; exactness, $K$, $G$ follow from $A_l=p^{-1}(pA_l)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
