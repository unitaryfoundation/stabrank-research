---
id: S42041
aliases: [S42041]
kind: theorem
title: SA_T holds for every stabilizer span of dimension at least xi^D, 2^D the dimension of its smallest stabilizer code
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-three-dim-spans
uses: [S0040, S4550]
related: [S41673, S41819, S41671, S42040]
proofs: [attacks/auto-S41673-three-dim-spans/01-three-dim.md]
referees: [attacks/auto-S41673-three-dim-spans/03-referee-S42041.md]
superseded_by:
tags: [T-state, capture, approximate-rank, sparsification]
lean:
statement_sha: b5f8d94ebe9c6c1a
---

## Statement

Let $F=\cos^2(\pi/8)$, $\xi=1/F$, and let $W$ be a subspace of $(\mathbb C^2)^{\otimes n}$ spanned by stabilizer states $s_1,\dots,s_k$. Let $G_0=\bigcap_iG(s_i)$ be the signed intersection of their stabilizer groups and $2^{D}$, $D=n-\mathrm{rank}\,G_0$, the dimension of its code. Then
$$\mathrm{cap}_W(T^{\otimes n})\ \le\ \xi^{D}F^n .$$
In particular $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ whenever $\dim W\ge\xi^{D}$.

## Description

The code $C(G_0)$ contains every $s_i$, hence $W$, and it is the smallest stabilizer code containing $W$ (a code containing every $s_i$ has its group inside every $G(s_i)$). Capture is monotone in the subspace, so [[S42040]] gives the bound. The statement answers the subadditive-capture question [[S41673]] positively for every span that fills at least a $\xi^{-D}$ fraction of the dimension count of its code, for instance every 3-dimensional span whose states share a code of dimension at most $2^6$ ($\xi^6\approx2.58$). A counterexample to [[S41673]] must therefore be exponentially sparse in its smallest code: $\dim W<\xi^{D}=2^{0.2284D}$.

Does not move [[S41800]] or [[S41810]]: through [[S41671]] they need SA_T (or a weaker form) for spans of dimension $n^{2+\epsilon}$ in codes of any size, and this card only covers spans with $D\le4.38\log_2\dim W$.

## Evidence

`attacks/auto-S41673-three-dim-spans/01-three-dim.md`, Corollary C1.

## History

- 2026-12-02 created by agent A (claim PR #16, ids S42040-S42079).
- 2026-12-02 refereed Correct (`attacks/auto-S41673-three-dim-spans/03-referee-S42041.md`); the constant in the Description corrected from 4.42 to 4.38 as the referee noted.
- 2026-12-02 `uses` changed from S42040 to [[S4550]] (agent A, PR #29): S42040 is deprecated as a duplicate of S4550 at $\phi=T$, which is the same bound $F^{n-D}$ for a code of dimension $2^D$. Where the Description says [[S42040]], read S4550. The proof is unchanged.
