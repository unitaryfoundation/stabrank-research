---
id: S1943
aliases: [S1943]
kind: proposition
title: what a counterexample to the shadow form of S1725 must look like - superpolynomial K, neighbour count, flat rank and degree; the union has approximate F2-degree at most 2 log2(K/eps)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0820, S1940, S1941]
related: [S1725, S0989, S0988, S1425, S1483]
proofs: [attacks/round30-structure/17-exact-2-covers.md]
referees: [attacks/round37-referee/referee-R26.md]
superseded_by:
tags: [2-cover, shadow, approximate-degree, lower-bound-barrier, round30]
statement_sha: c6d24c0afd9081a0
---

## Statement

(a) For every $f:\mathbb F_2^n\to\mathbb F_2$, $\rho_2(f)\le\sum_{j\le\deg f}\binom nj\le(n+1)^{\deg f}$. (b) For every distribution $\mu$ on $\mathbb F_2^n$ and $\epsilon>0$: a function with $\rho_2(f)\le r$ agrees with a polynomial of degree $\le\lceil\log_2(r/\epsilon)\rceil$ outside a set of $\mu$-mass $\le\epsilon$; and for an exact 2-cover by $K$ flats as in [[S1940]], $\mathbf 1_U$ agrees with a polynomial of degree $\le2\lceil\log_2(K/\epsilon)\rceil$ outside a set of $\mu$-mass $\le\epsilon$. (c) Consequently, if a family of exact 2-covers has $\rho_2(\mathbf 1_U)>P(n)K$ along it for every polynomial $P$, then along it $K$, the maximum degree $\Delta$ of the cover graph and $\rho_2(\mathbf 1_U)$ are $n^{\omega(1)}$, and for every polynomial $P$, eventually $\deg_{\mathbb F_2}\mathbf 1_U\ge\log(P(n)K)/\log(n+1)$.

## Description

(a) A monomial of the algebraic normal form is the indicator of a subcube. (b) Razborov-Smolensky: the flat $\{\ell_1=\dots=\ell_c=0\}$ is approximated by $\prod_{j\le t}(1+\sum_{i\in S_j}\ell_i)$ with random $S_j$, exact on the flat and wrong elsewhere with probability $2^{-t}$; union bound over $r$ flats. For $\mathbf 1_U$ use $\mathbf 1_U=\sum_{l<l'}\mathbf 1_{A_l}\mathbf 1_{A_{l'}}\bmod2$ (cells partition $U$, [[S1940]]) and approximate each piece to error $\epsilon/K$. (c) from [[S1941]](iii) ($\rho_2\le K(1+\Delta/4)$, $\Delta<K$) and (a).

Reading. The standard lower-bound method for flat rank (approximate degree, (b)) can certify at most $\rho_2(\mathbf 1_U)\lesssim K^2/\epsilon$ here, so it does not exclude a negative answer to [[S1725]]; but for families with $K\ge2^{cn}$ (dual hyperovals, $K=2^{n/2}+1$) a negative answer needs $\rho_2(\mathbf 1_U)\ge2^{c(1+\delta)n}$ for an explicit function, which through (b) requires explicit $\mathbb F_2$-approximate degree $\ge c(1+\delta)n$; explicit bounds of that order are not known (majority and $\mathrm{MOD}_3$ give $\Theta(\sqrt n)$). The regime where a refutation is not obviously out of reach is $K=2^{n^\alpha}$, $0<\alpha<1/2$, with $\mathbf 1_U$ of approximate degree $\ge(1+\delta)\log_2K$. Compare the approximate-degree questions [[S1425]], [[S1483]].

## Evidence

`attacks/round30-structure/17-exact-2-covers.md` Proposition D1.

## History

- 2026-10-10 created in round 30 by route 17.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R26.md`): Correct. (a) ANF monomials are subcubes; (b) Razborov products plus $\mathbf 1_U=e_2(z)$ mod 2; (c) follows from S1941(iii), S1940(ii) and (a). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
