---
id: S1122
aliases: [S1122]
kind: theorem
title: for n >= 466 every decomposition of 1_{Lambda_2} with all piece depths <= 2 has more than n terms; so chi(D^n_2) <= n forces depth >= 3 (>= 4 if real)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0763, S1120]
assumes: []
concludes: []
related: [S0311, S0620, S0726, S1121, S0346, S0341]
proofs: [attacks/round29-depth/26-second-layer-exact.md, scripts/r29_26_thresholds.py]
referees: [attacks/round29-depth/28-referee-26.md]
superseded_by:
tags: [exact, 2-adic, Dicke, second-layer, computation]
lean:
statement_sha: 57313ced2ae54027
---

## Statement

Let $n\ge466$ and $\mathbf 1_{\Lambda_2}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ be an exact decomposition with $\delta_l=\max(0,-v_\varpi(b_l))\le2$ for every $l$. Then $M>n$. If $\delta_l=0$ for every $l$, then $M>n$ already for $n\ge384$. Consequently, if $\chi(D^n_2)\le n$ for some $n\ge466$, then every optimal decomposition has a piece with $\delta_l\ge3$, and it has one with $\delta_l\ge4$ if every $\tau_l\in\{\pm1\}$. At $n=10^3$, a decomposition with $M\le n$ has $\max_l\delta_l\ge11$.

## Description

[[S1120]] at $k=2$ with all $\delta_l\le e$ gives $M\ge\lceil N/D_2(a+2+e)\rceil$. An exact integer check covers $466\le n\le10^4$ (the last failure is at $n=465$; at depth $0$ it is $n=383$). For $n>10^4$ use $D_2(a+4)\le(2\log_2n+5)^2/2<(n-1)/2$.

The consequence clauses: an optimal decomposition has linearly independent pieces, so $b$ is the unique solution of a linear system over $\mathbb Q(i)$ and lies in $\mathbb Q(i)$. The real case: real pieces give a system over $\mathbb Q$, hence rational coefficients, so every $\delta_l=2\max(0,-v_2(b_l))$ is even (this is the argument of round 29 route 08's card S0763(c), which enters the ledger with route 08; the clause above is self-contained and does not depend on it).

Against the ledger: the $\pi$-adic level counting of [[S0346]](4) is met by $n/2+O(\log n)$ terms at depth $2$ or $3$, so at depth $\le2$ this closure bound is strictly stronger for large $n$ (different argument, no conflict); the $(3/32)n^2$-term depth-$2$ decomposition of [[S0341]](1) is consistent with the forced $\Theta(n^2/\log^2n)$. Below $n\approx190$ this bound is weaker than the linear bound [[S0311]] at every depth. The depth-$2$ profiles of [[S0726]] at $n\le10$ are therefore not forced by the closure. Forced $M$ at depths $0,2,4,6$: $41,33,26,22$ at $n=100$, and $2154,1804,1533,1318$ at $n=1000$.

## Evidence

`uv run --with numpy python scripts/r29_26_thresholds.py 10000`; route file Corollary 2.3, Computed 3.1, Section 5 (output).

## History

- 2026-10-10 created in round 29 by route 26.
- 2026-10-10 refereed Correct by round 29 route 28 (`attacks/round29-depth/28-referee-26.md` §3: thresholds $383,465,603,759$ and the $n=1000$ depth $11$ reproduced by the independent exact script `scripts/r29_28_check.py`; tail $n>10^4$ checked). Fixes before first build: Description spells out why optimal decompositions have unique $\mathbb Q(i)$ (real case: rational) coefficients and compares with S0346, S0341; `related` += S0346, S0341. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
