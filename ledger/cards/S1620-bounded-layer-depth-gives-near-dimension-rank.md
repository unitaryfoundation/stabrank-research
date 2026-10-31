---
id: S1620
aliases: [S1620]
kind: theorem
title: bounded layer depth gives near-dimension rank - e_min(1_{Lambda_k}) <= e implies chi(D^n_k) >= N / D_k(a_N - 1 + ceil(k(e+3)/2)) >= ((n-k+1)/(k(log2 n + (e+5)/2)))^k
status: refereed
priority: high
date: 2026-10-10
round: attacks/round30-structure
uses: [S0004, S0041, S0100, S0620]
assumes: []
concludes: []
related: [S0727, S0624, S0625, S0633, S1122, S1142, S1143]
proofs: [attacks/round30-structure/01-bounded-depth.md, scripts/r30_01_invert.py]
referees: [attacks/round30-structure/10-referee-01.md, attacks/round36-referee/referee-N55.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, general-k, lower-bound]
statement_sha: 4f5fa51085362726
---

## Statement

Let $n\ge k\ge2$, $e\ge0$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$ and $T_e=a_N-1+\lceil\frac k2(e+3)\rceil$. If $e^{\min}(\mathbf 1_{\Lambda_k})\le e$, then
$$\chi(D^n_k)\ \ge\ \Big\lceil\frac N{D_k(T_e)}\Big\rceil\ \ge\ \Big(\frac{n-k+1}{k\,(\log_2n+\frac{e+5}2)}\Big)^k ,$$
and for fixed $k$ and $e$ the middle term is $(1-o(1))\,(n/(k\log_2n))^k$ as $n\to\infty$.

## Description

[[S0620]] inverted at a rank-attaining span: such a span $V$ with $e^{\min}(V,\mathbf 1_{\Lambda_k})\le e$ exists by hypothesis and has $\dim V=\chi(D^n_k)$, and $D_k$ is nondecreasing. The clean form uses $D_k(T)\le\binom{T+k}k\le(T+k)^k/k!$ (Vandermonde), $N\ge(n-k+1)^k/k!$, $a_N\le k\log_2n$ (as $\log_2k!\ge1$) and $\lceil\frac k2(e+3)\rceil\le\frac k2(e+3)+\frac12$, so $T_e+k\le k(\log_2n+\frac{e+5}2)$. The bound is uniform in $k$, which is what makes the uniform reading of [[S0727]] near-exponential ([[S1621]]).

Reading: bounded exchange depth of the layer is the same as rank within a $(k\log_2n)^k$ factor of the dimension count $\binom nk$. At $k=2$, $e=2$ it is the count of [[S1122]] ($\Theta(n^2/\log^2n)$). The hypothesis is over rank-attaining spans only and must stay so: [[S1142]] gives spans of dimension $\chi(D^n_k)+O_k(n^{k-1})$ with any even depth up to about $2n$.

## Evidence

- `attacks/round30-structure/01-bounded-depth.md` Theorem 1.1.
- `uv run --with numpy python scripts/r30_01_invert.py 20000` (exact integers): the clean form never exceeds $\lceil N/D_k(T_e)\rceil$ for $k\in\{2,3,4\}$, $e\in\{0,2,4\}$, $n\le2\cdot10^4$; values at $k=3$, $e=2$: $62$, $23156$, $1.09\cdot10^7$ at $n=100,10^3,10^4$. `... r30_01_invert.py 400000 3 2`: at $k=3$, $e=2$ the bound is $\ge n^2$ for every $n\ge195411$ (last failure $195410$; checked exactly to $4\cdot10^5$, beyond by the clean form, whose ratio to $n^2$ exceeds $1$ at $4\cdot10^5$ and increases).

## History

- 2026-10-10 created in round 30 by route 01.
- 2026-10-10 refereed Correct by round 30 route 10 (`attacks/round30-structure/10-referee-01.md`): inversion of [[S0620]] and every step of the clean form re-derived (also valid for real $e\ge0$, since $a_N<k\log_2n$ strictly); uniformity in $k$ confirmed; `r30_01_invert.py 20000` and `400000 3 2` re-run with identical output. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N55.md`): Correct. Direct inversion of [[S0620]]; all four clean-form estimates and the asymptotics check; bound holds even at $n=k$. |
