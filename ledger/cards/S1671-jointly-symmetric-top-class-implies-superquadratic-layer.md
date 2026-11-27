---
id: S1671
aliases: [S1671]
kind: theorem
title: a positive answer to S1662 implies chi(D^n_k) >= n^(2+eps) at that layer (S0622), hence the goal
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0004, S0041, S1668]
assumes: [S1662]
concludes: [S0622]
related: [S0623, S0023, S1670]
proofs: [attacks/round30-structure/03-symmetry-classes.md]
referees: [attacks/round30-structure/12-referee-03.md]
superseded_by:
tags: [Dicke, symmetry, reduction, general-k]
statement_sha: f24766592513a78c
---

## Statement

If for some $k\ge3$, $\theta<1-\frac2k$ and all large $n$ the layer $\mathbf 1_{\Lambda_k}$ has a rank-attaining decomposition whose negative pieces are jointly $\mathrm{Sym}(\Omega)$-invariant with $|[n]\setminus\Omega|\le\theta\log_2n$ (a positive answer to [[S1662]]), then for every $\epsilon>0$ with $\theta<1-\frac{2+\epsilon}k$, $\chi(D^n_k)\ge n^{2+\epsilon}$ for all large $n$; in particular [[S0622]] holds.

## Description

Let $M=\chi(D^n_k)$ and suppose $M\le n^{2+\epsilon}$. [[S1668]] with $Y$ the Young subgroup of $\Omega$ and singletons, $W'_Y=\emptyset$, $d=\sigma(Y)=6\cdot2^{|[n]\setminus\Omega|}\le6n^\theta$, gives $e_*(n,M)\le d\log_2d\le6n^\theta\log_2(6n^\theta)$, while $e_*(n,M)\ge\frac2{k^2}n^{1-(2+\epsilon)/k}-O(\log n)$. Since $1-\frac{2+\epsilon}k>\theta$ this fails for large $n$. The goal follows from [[S0622]] by [[S0623]]. Rank-attainment enters only through $M=\chi$: the argument excludes joint symmetry for every decomposition with at most $n^{2+\epsilon}$ pieces.

## Evidence

Route file Corollary 4.3 and Section 5, obstruction item 1.

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 refereed Correct by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 8): the contradiction $\frac2{k^2}n^{1-(2+\epsilon)/k}-O(\log n)\le6n^\theta\log_2(6n^\theta)$ for large $n$ re-derived; the conclusion is [[S0622]]'s Statement with the same $k\ge3$; `assumes: [S1662]`, `concludes: [S0622]`, hypothesis kept out of `uses`. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
