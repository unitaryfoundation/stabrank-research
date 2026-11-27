---
id: S1661
aliases: [S1661]
kind: computation
title: the 18-ray symmetric dictionary reproduces the unique layer optima; S_n-orbits and joint Young symmetry of the known witness spans for n <= 10
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0004, S0041, S0371, S0726, S0765, S1660, S1663]
related: [S1160, S0316, S1668, S1646, S1647]
proofs: [attacks/round30-structure/03-symmetry-classes.md, scripts/r30_03_sym.py, scripts/r30_03_orb.py]
referees: [attacks/round30-structure/12-referee-03.md]
superseded_by:
tags: [Dicke, symmetry, computation, ground-truth]
statement_sha: c9d0deca81985f11
---

## Statement

(a) For $n=6,7$ the normalised $\mathrm{Sym}(n)$-invariant stabilizer functions are exactly the 18 of round 15. (b) Among decompositions of $\mathbf 1_{\Lambda_k}$ into symmetric stabilizer states, the shortest are unique at $(n,k)=(5,2),(6,2),(6,3),(7,3),(8,4)$, with $2,3,2,3,3$ terms: $\frac12(\mathbf 1_P\pm(-1)^{\sigma_2}\mathbf 1_P)$ on a parity coset $P$, plus $-\delta_{\mathbf 1}$ at $(6,2),(7,3)$ and $-(\delta_0+\delta_{\mathbf 1})$ at $(8,4)$; at $(7,2)$ there is none with at most $6$ terms. (c) In the Dicke-cell witness decompositions of [[S0726]] and [[S0765]] with $k\ge2$, namely $(4,2),(5,2),(6,2),(6,3),(7,3),(8,4)$, $(7,2)$ six terms, $(8,2)$ six and seven terms, $(8,3)$ six terms, $(9,2)$ eight terms and $(10,2)$ nine terms, the top class (pieces of valuation $-2$) and its joint Young blocks (components of the transpositions fixing every top-class ray) are: at $(4,2)$ empty; at every other cell with $n\le8$ a sieve pair jointly symmetric on a block of size $\ge n-2$ (blocks $[n]$, $[6,1]$, $[7,1]$, $[8]$, $[6,2]$); $(9,2)$: four pieces, joint blocks $[4,3,2]$; $(10,2)$: eight pieces, joint blocks $[5,2,1,1,1]$, piece defects $5,5,5,5,5,5,3,5$. The $S_n$-orbits of the decompositions have $1$ element at the six cells with $\chi\le3$, and $105,840,420,105$ elements at the six-term $(7,2)$, six-term $(8,2)$, seven-term $(8,2)$ and six-term $(8,3)$ cells, and $15120$, $15120$ at $(9,2)$, $(10,2)$; every top-class ray has orbit $\le2520$.

## Description

Checks of [[S1660]] and of the symmetry vocabulary of [[S1663]] on everything known. (b) agrees with the uniqueness of [[S0371]] at its four cells $(5,2),(6,2),(7,3),(8,4)$ (by [[S1660]](c) the unique optimum is symmetric, so it is the unique shortest symmetric decomposition) and makes their top classes explicit: always the fully symmetric sieve pair of [[S1160]]. At $(6,3)$ [[S0371]] claims no uniqueness, so (b) says only that the shortest symmetric decomposition is unique there. The $W_n$ witnesses of [[S0726]] were not run. Route 02's [[S1646]] is the companion check of phase invariance of all witness pieces. (c): up to $n=8$ all symmetry breaking sits in the depth-$0$ pieces; at $n=9,10$ the top class itself is no longer symmetric on a large block, so [[S1668]] gives nothing there. At these sizes "polynomial" and "exponential" orbits cannot be told apart.

## Evidence

Route file Sections 6.1, 6.3. Commands: `uv run --with numpy python scripts/r30_03_sym.py check 7` (and `check 6`); `... dec 5 2 3`, `dec 6 2 3`, `dec 6 3 2`, `dec 7 3 3`, `dec 8 4 3`, `dec 7 2 6`; `uv run --with numpy python scripts/r30_03_orb.py D42 D52 D62 D63 D73 D84 D72 D82 D83 D82r7 D92 D102` (laptop only: reads the private witness files through `scripts/r29_06_layer.py` and prints numbers; BFS orbits exact below the cap, which was never reached). Exact arithmetic.

## History

- 2026-10-10 created in round 30 by route 03.
- 2026-10-10 refereed by round 30 route 12 (`attacks/round30-structure/12-referee-03.md` Section 2): `check 6`, `check 7`, the six `dec` runs and `r30_03_orb.py` on all 12 cells re-run on the laptop, every number reproduced. Correct after a Statement fix made before the first build: (c) said "all cells with $n\le8$: a sieve pair" and "In the witness spans of S0726", but the $(4,2)$ witness has no negative piece and the $W_n$ witnesses of S0726 were not run; the new (c) names the cells run, excepts $(4,2)$, and lists the orbit sizes per cell (old text in the referee file, Section 10). Description: the $(6,3)$ caveat. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
