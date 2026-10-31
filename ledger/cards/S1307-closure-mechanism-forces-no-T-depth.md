---
id: S1307
aliases: [S1307]
kind: proposition
title: the 2-adic closure mechanism of round 24 Thm 4.2 forces no depth for the full-support unit target t_n (degree-k tests, k >= 4)
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S1300, S1303, S0620, S4170]
assumes: []
concludes: []
related: [S1302, S0302, S0303, S1344, S1345]
proofs: [attacks/round29-depth/35-tstate-depth.md]
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [exact, 2-adic, T-state, barrier, exchange]
lean:
statement_sha: aeee8bc2a6c8f14c
---

## Statement

Let $t_n=\sum_lc_l\tau_l\mathbf 1_{A_l}$ ($c_l\in\mathbb Q(\omega)$), $T\le n-1$, $U$ the union of the $A_l$ with $\dim A_l\le T$, $e=\max(0,-\min_{\dim A_l>T}v_\pi(c_l))$, $k\ge4$. For every $0/1$ test $p=p_1p_2$ with $\deg p_1\le k$, $p_1|_U=0$, and $p_2$ a product of $a$ affine forms, one has $v_\pi(\sum_xp(x)t_n(x))\ge\frac4k(n-a)-4$, while the high side of the proof of round 24 Thm 4.2 is bounded below only by $-e+\frac4k(T+1-a)-4$; hence $e+v_\pi(\sum_xp\,t_n)<\frac4k(T+1-a)-4$ never holds, and the argument of that theorem yields no lower bound on $e$ for any $T$, $U$, $p$.

## Description

Why the layer engine ([[S0620]], round 24 Thm 4.2 behind [[S0052]]) has no direct $T$-state analogue. For $\mathbf 1_{\Lambda_k}$ the test isolates a point of $\Lambda_k\setminus U$ with $a=\lceil\log_2\binom nk\rceil$ affine forms and the target side is a unit: the holes of the layer make it shallow. For $t_n$ (support $2^n$, unit amplitudes) isolating a point needs $a=n$, and every test on a large flat sees a $T$-Gauss sum at least as divisible as that of a full-dimensional piece ([[S1303]](a), twisted form: per-variable valuation $\min(1,4/k)=4/k$, minus $4$ for $p=\frac12(1-(-1)^{p_1})$). In the notation of S0620: $N=2^n$, $a_N=n$, and the threshold $T\ge a_N-1+\frac k2(e+3)$ exceeds every possible piece dimension. For $k\le3$ the same computation gives only bounds $d\gtrsim2T-n$ from pieces of dimension $T>n/2$, the covering bound [[S1303]]. Consequence: a direct $T$-version of the exchange route needs a depth-forcing principle using cancellation between weight classes, i.e. it must pass through layers ([[S1302]], [[S0302]], [[S0303]]). Relation to [[S1345]](1) (refereed): that card says the per-piece closure inequality of [[S1344]] is void for every $\mathbb Q(i)$-valued unit target with support $>2^{n-3}$, at every degree $j\ge2$ and depth; applied to the cat parts $t^\pm_n$ (support $2^{n-1}$; by [[S1301]](b) a decomposition of $t_n$ of $\pi$-depth $d$ gives decompositions of $t^\pm_n$ with the same pieces and $\varpi$-depth $\le\lceil d/2\rceil$) it already shows that closure forces nothing through the $\mathbb Q(i)$-rational parts of $t_n$. The present card is an independent, complementary statement (target $t_n$ over $\mathbb Q(\zeta_8)$ itself, every single test, $k\ge4$); the two are consistent. Consistent with the data: $e^{\min}_\pi\le5$ on every known span of $T^{\otimes n}$, $n\le7$ (S1304, S1305).

## Evidence

`attacks/round29-depth/35-tstate-depth.md` Proposition 5.2 and the paragraph "Why" after it.

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 refereed Correct after fixes by round 29 route 48 (`attacks/round29-depth/48-referee-35.md` S1307): high side $\ge-e+\frac4k(T+1-a)-4$ and target side $\ge\frac4k(n-a)-4$ (twisted $T$-Gauss sum, $k\ge4$) re-derived; the contradiction would need $e<\frac4k(T+1-n)\le0$. Not a corollary of [[S1345]] (that card is about $\mathbb Q(i)$-valued unit targets and the final counting inequality; it applies to the cat parts $t^\pm_n$ via S1301 and gives the same conclusion for them at every $j\ge2$); consistent with it. Fixes: S1344, S1345 added to `related`, one paragraph on the relation added to the Description. Status set to refereed.
- 2026-10-30 $k\ge4$: analyses the pairing of S4170(3); attacks/round36-referee/Y1-report.md.
