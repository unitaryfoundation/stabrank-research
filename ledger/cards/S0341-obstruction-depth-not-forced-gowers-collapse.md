---
id: S0341
aliases: [S0341]
kind: theorem
title: closed route: depth is not forced (a (3/32) n^2 decomposition of delta_{n,2} with coefficients in {+-1, +-1/2}); Gowers norms of stabilizer states depend on the dimension alone
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0312]
related: [S0054, S0057, S0346, S0342]
proofs: [writeup/series/08b_obstructions_analytic.tex, attacks/dicke-program/proofs/algebraic_route.tex]
referees: [attacks/round36-referee/referee-N49.md]
superseded_by:
tags: [Dicke, obstruction, closed-route, 2-adic]
statement_sha: e9c094bdd1878274
---

## Statement

(1) For every $n$, $\delta_{n,2}$ has a decomposition with all coefficients $1$ (its point masses), and for all large $n$ one with at most $(3/32)n^2+o(n^2)$ terms whose coefficients lie in $\{\pm1,\pm\frac12\}$, so of $\pi$-adic depth $2$ ($\pi=1+i$); no argument bounding $r$ from below by the depth $-\min_iv_\pi(c_i)$ certifies more than it certifies at depth $2$, and the depth of a minimal decomposition is at most $r\log_2r$. (2) For a stabilizer state $s$ of dimension $d$ on $n$ qubits and every $j\ge3$, $\|s\|_{U^j}^{2^j}=2^{(j+1)(d-n)}$; hence every inequality built from Gowers norms of the terms and the target is the coefficient-weighted statement $\sum_i|c_i|2^{(d_i-n)/p_j}\ge\|\delta_{n,k}\|_{U^j}$ or a consequence, blind to the phases, and at $j=3$ it is implied by the $L^2$ triangle inequality.

## Description

Note 8b, Theorems 4 and 6 (route record). Also there: coefficients of a minimal decomposition lie in $\mathbb Q(i)$ (Lemma 1), the $\pi$-adic reduction (Proposition 2: if all valuations are $\ge0$ then $r\ge\rho_2(\delta_{n,k})$, the $\mathbb F_2$ flat rank; otherwise the least-valuation supports carry an $\mathbb F_2$ relation), and $\lceil(n-1)/2\rceil\le\rho_2(\delta_{n,2})\le n^2/8+O(n\log n)$ (Proposition 3). The depth-$2$ decomposition is the sixteen-edge tiling of [[S0312]]. The order of $\rho_2(\delta_{n,2})$ is open ([[S0342]]). Farrokh's 2-adic depth program ([[S0054]], [[S0057]]) asks the dual question for optimal decompositions at $k=5$; [[S0346]] is the Dicke program's level-counting version.

## Evidence

`writeup/series/08b_obstructions_analytic.tex` (Lemma 1, Propositions 2, 3, 5, Theorems 4, 6); source `attacks/dicke-program/proofs/algebraic_route.tex`.

## History

- 2026-10-02 card created from Note 8b of the Dicke series (closed route).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N49.md`): Minor. Every clause rechecked from Note 8b. Slip: $p_j$ and the unit-entry, expectation-norm convention are unstated. "Minimal" is safe here: Lemma 1 needs only independence of the terms. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
