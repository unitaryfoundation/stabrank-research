---
id: S1725
aliases: [S1725]
kind: question
title: Q - does the union U of an exact 2-cover by K flats always have integral rank chi_R(1_U) at most P(n) K for a polynomial P?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0820]
related: [S0985, S0989, S0988, S1720, S1721, S0764]
proofs: []
referees: [attacks/round30-structure/14-referee-06.md]
superseded_by:
tags: [question, integral-rank, division, 2-cover, round30]
statement_sha: 83b007bf8e4fe66a
---

## Statement

Let $A_1,\dots,A_K$ be flats of $\mathbb F_2^n$ with $\sum_l\mathbf 1_{A_l}=2\cdot\mathbf 1_U$ (every point of $U=\bigcup_lA_l$ in exactly two of them). Is there a polynomial $P$, independent of the family, with $\chi_R(\mathbf 1_U)\le P(n)K$? Shadow form: is $\rho_2(\mathbf 1_U)\le P(n)K$?

## Description

By [[S1721]] the question sandwiches the linear division lemma at multiplicity $\le3$. A yes to the integral-rank form implies it, since $\chi_R(f/\varpi)\le(3\lfloor n/2\rfloor+4)K+\chi_R(\mathbf 1_U)$. Conversely $\mathrm{DL}(P)$ at multiplicity $\le3$ implies the shadow form with $2P$, since the real cover itself has $\chi_R(h/\varpi)\ge\frac12\rho_2(\mathbf 1_U)$. It does not imply the integral-rank form: a second division would act on a representation of uncontrolled multiplicity. A no to the shadow form refutes $\mathrm{DL}(P)$ for every polynomial $P$ ([[S0988]]). A yes to [[S0989]] realised by an exact $2$-cover ($e_2=\mathbf 1_U$) gives such a no; the converse need not hold, since a no need not reach $K^{1+\delta}$. Known: $\chi_R(\mathbf 1_U)\le K+\beta(G)\le K+K^2/4$, with $\beta$ the bipartization number of the cover graph (pieces adjacent when they meet), so a yes holds with $P=1$ on bipartite covers (two flat partitions of $U$). The dense non-bipartite dual-hyperoval cover of $\mathbb F_2^{2d}$ ($K=2^d+1$ lines of $\mathbb F_{2^d}^2$, cover graph $K_K$) still has $\mathbf 1_U$ a disjoint sum of $K-1$ flats (its columns meet $U$ in hyperplanes). A counterexample needs $K=n^{\omega(1)}$ and many odd cycles in the cover graph whose cells are not refined by few flats.

## Evidence

`attacks/round30-structure/06-log-enlargement.md` Proposition B3, Reading (2), and the hyperoval test (checked by `scripts/r30_06_check.py`).

## History

- 2026-10-10 created in round 30 by route 06.
- 2026-10-10 checked by round 30 route 14 (`attacks/round30-structure/14-referee-06.md`). The question is well posed. Description corrected; the old text read "By [[S1721]] a yes is equivalent, up to the factor $2$ and linear terms, to the linear division lemma at multiplicity $\le3$ ... A no for the shadow form answers [[S0989]] (here $e_2=\mathbf 1_U$) and refutes $\mathrm{DL}(P)$ for every polynomial $P$". The corrections:
  - It is a sandwich. The integral-rank form implies linear DL at multiplicity $\le3$, which implies only the shadow form with $2P$.
  - A yes to S0989 by an exact $2$-cover gives a no here, not conversely.

  Stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
