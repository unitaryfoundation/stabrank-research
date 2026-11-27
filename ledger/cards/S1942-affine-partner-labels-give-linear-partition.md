---
id: S1942
aliases: [S1942]
kind: theorem
title: affine partner labels - if the label of the partner piece is piecewise affine on every piece, the union of an exact 2-cover is a disjoint union of at most r sum m_l flats; dense symplectic covers with superpolynomial K satisfy it
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0820, S1940, S1941]
related: [S1725, S1721, S0987]
proofs: [attacks/round30-structure/17-exact-2-covers.md]
referees: [attacks/round37-referee/referee-R26.md]
superseded_by:
tags: [2-cover, integral-rank, shadow, dual-hyperoval, round30]
statement_sha: a884e25b290ea528
---

## Statement

In the setting of [[S1940]], for $x\in U$ on pieces $l\ne l'$ call $l'$ the partner of $x$ on $A_l$. Let $\lambda:[K]\to\mathbb F_2^r$ take distinct values on adjacent pieces, and suppose each $A_l$ is partitioned into flats $B_{l,1},\dots,B_{l,m_l}$ with affine maps $\phi_{l,j}:B_{l,j}\to\mathbb F_2^r$ such that $\phi_{l,j}(x)=\lambda(\text{partner of }x\text{ on }A_l)$. Then $U$ is a disjoint union of at most $r\sum_lm_l$ flats, so $\rho_2(\mathbf 1_U)\le\chi_R(\mathbf 1_U)\le r\sum_lm_l$. Example: for $m\ge1$, a nondegenerate alternating form $Z$ on $\mathbb F_2^{2m}$ and the functional $\zeta$ on $\wedge^2\mathbb F_2^{2m}$ with $\zeta(a\wedge b)=Z(a,b)$, the flats $A_a=\{(x,x\wedge a):Z(x,a)=1\}$ ($a\ne0$) of the affine hyperplane $\{\zeta=1\}$ of $\mathbb F_2^{2m}\oplus\wedge^2\mathbb F_2^{2m}$ form an exact 2-cover with $K=2^{2m}-1$ pieces of dimension $2m-1$ in dimension $n=\binom{2m+1}2-1$, cover graph the symplectic graph ($a\sim b$ iff $Z(a,b)=1$, $\beta(G)\ge K(2^{2m-1}-2^{m-1})/4$), and partner $a+x$; so $\pi(U)\le2mK$ (and its columns give $\pi(U)\le K$).

## Description

Proof: orient each edge towards the lexicographically larger label; by [[S1941]](i) $U=\bigsqcup_lO_l$ with $O_l$ the points of $A_l$ whose partner has a larger label, and $\{v>_{\rm lex}c\}$ is a disjoint union of at most $r$ flats of $\mathbb F_2^r$, whose preimages under the $\phi_{l,j}$ are flats. Bipartite covers are the case $r=1$. The regular dual hyperoval ($A_t=\{x=ty+t^2\}$, $A_\infty=\{y=0\}$, partner $t+y$) gives $\pi(U)\le(e+1)(K-1)$ the same way. The symplectic example (a dimensional dual hyperoval of Huybrechts type made affine by the hyperplane $\zeta=1$; with a functional of $x$ instead of $\zeta$ the cover is bipartite) shows that a dense non-bipartite cover with $\beta(G)=\Theta(K^2)$ and $K=2^{\Theta(\sqrt n)}$ superpolynomial can still be linear: so density, odd cycles and superpolynomial $K$ together do not refute [[S1725]]. All bilinear families $\{(x,B(x,a))\}$ with $\ker B(x,\cdot)=\{0,x\}$ behave the same way. The mechanism fails when partner maps are not affine, e.g. dual hyperovals of non-translation o-polynomials (Segre, Lunelli-Sce), where the columns are not flats either.

## Evidence

`attacks/round30-structure/17-exact-2-covers.md` Theorem C1, Examples C2, Remark C3; the symplectic example checked for $m=1,2$ by `uv run --with numpy python scripts/r30_17_dho.py 2` (exactness, partner $a+x$, $15$ flat columns, exact $\beta=24$ at $K=15$).

## History

- 2026-10-10 created in round 30 by route 17.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R26.md`): Correct. Lexicographic orientation partitions $U$ into at most $r\sum m_l$ flats. The symplectic example, $K$, $n$, graph, eigenvalues, $\beta$ bound, partner and columns all checked directly. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
