---
id: S1666
aliases: [S1666]
kind: theorem
title: junta exclusion - for c <= k-1 and n >= k+5c+5 the layer is not a combination of stabilizer states of defect <= c, so every decomposition has a piece of defect >= k
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0041, S1663, S1664, S1665]
related: [S0343, S0340, S1160, S1661, S1668]
proofs: [attacks/round30-structure/03-symmetry-classes.md, scripts/r30_03_junta.py, scripts/r30_12_junta_exact.py]
referees: [attacks/round30-structure/12-referee-03.md]
superseded_by:
tags: [Dicke, symmetry, obstruction, structure]
statement_sha: fe2158d989916ac1
---

## Statement

Let $k\ge1$, $0\le c\le k-1$ and $n\ge k+5c+5$. Then $\mathbf 1_{\Lambda_k}$ is not a $\mathbb C$-linear combination of stabilizer states $s$ with $\delta(s)\le c$ (each piece with its own block $\Omega_s$). Hence for $n\ge6k$ every decomposition of $\mathbf 1_{\Lambda_k}$, of any length, has a piece with $\delta(s)\ge k$, and if moreover $n\ge9$ and $\binom nk\le\frac12\binom n{\lfloor n/2\rfloor}$, a piece whose $S_n$-orbit has at least $\binom nk$ rays.

## Description

Average the identity over $S_n$. By [[S1664]] a piece of defect $d\le c$ is $g(x_\Delta,|x_\Omega|)$ with $g(a,\cdot)$ 4-periodic on the interior, and $\Pr[x_\Delta=a\mid|x|=w]=w^{\underline j}(n-w)^{\underline{d-j}}/n^{\underline d}$ ($j=|a|$) is a polynomial of degree $d$ in $w$; so on $w\in[c+1,n-c-1]$ the averaged identity is, on each residue class mod 4, a polynomial of degree $\le c$, while $[w=k]$ takes the values $1,0,\dots,0$ at $k,k+4,\dots,k+4(c+1)$, all in the window. The orbit clause is [[S1665]](b) with $c=k-1$. Sharp in $c$ (the $\binom nk$ point masses have defect $k$). It is the "orbit-symmetric" statement round 15 §4 asked for, and the per-piece analogue of round 15 Theorem 4 (common Young subgroup). It concerns the decomposition as a whole and is consistent with the profile cap [[S0343]]: one point mass escapes it. Low-defect pieces exist in every known witness (the sieve pair of [[S1160]] has $\delta=0$), so the theorem says the symmetry breaking must happen somewhere, typically in the depth-$0$ pieces ([[S1661]]).

## Evidence

Route file Theorem 3.1 and Corollary 3.2. Sharpness of the threshold for the function spaces $\sum_{|\Delta|\le c}\mathcal S_\Delta$ (which contain all defect-$\le c$ pieces): `uv run --with numpy python scripts/r30_03_junta.py N K C` gives the layer in the span at $(11,2,1)$ and $(12,3,1)$, not in it at $(12,2,1)$, $(13,3,1)$, $(7,2,0)$ (float rank of 0/1 matrices; route file 6.4). Exact confirmation (referee, route 12): the span is $S_n$-invariant, so membership reduces to the $S_n$-averaged generators (weight functions on $0..n$); `uv run --with numpy python scripts/r30_12_junta_exact.py N K C` (rational elimination) reproduces all six answers and adds $(17,3,2)$, $(23,4,3)$ IN, $(18,3,2)$, $(24,4,3)$ NOT in: the threshold $n\ge k+5c+5$ is exactly sharp for the function space at $c=1,2,3$. The proof itself proves this function-space form. Whether stabilizer states alone reach the layer at $n=k+5c+4$ is not known. The orbit clause depends on the literature theorem of [[S1665]](b); the main clause does not.

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 refereed Correct by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 5): averaging, the falling-factorial polynomial, the window $[c+1,n-c-1]$ and the threshold $k+4(c+1)\le n-c-1$ re-derived; sharpness re-run exactly (Evidence). Status set to refereed (effective status of the orbit clause limited by [[S1665]]).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
