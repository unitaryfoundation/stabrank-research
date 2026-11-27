---
id: S0185
aliases: [S0185]
kind: proposition
title: depth of optimal decompositions of W_n: lossless restriction for even n, e_max(W_n) <= e_max(W_{n-2}) + 2, and <= 2 for n <= 6
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0004, S0030, S0041, S0100, S0180, S0184, S0201, S4220]
related: [S0186, S0057, S0056, S0031]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: [attacks/round29-depth/24-referee-r25-05.md, attacks/round36-referee/referee-N59.md]
superseded_by:
tags: [W-state, exact, 2-adic, exchange]
statement_sha: 6fed904e37f80db9
---

## Statement

Let $e_{\max}(W_n)$ be the largest 2-adic depth of a rank-attaining decomposition of $W_n=\mathbf 1_{E_n}$ and $e^{\min}(W_n)$ the least. Then: (i) $e^{\min}(W_n)=0$ (pairs $\mathbf 1_{\{e_{2k-1},e_{2k}\}}$) and rank-attaining decompositions of depth exactly $2$ exist for $n\ge3$ (a block $W_4=\frac12\mathbf 1_{O_4}+\frac12(-1)^{e_2}\mathbf 1_{O_4}$); (ii) for even $n$ no piece of a rank-attaining decomposition lies inside a coordinate hyperplane $\{x_i=1\}$, the restriction to $\{x_i=0\}$ is a rank-attaining decomposition of $W_{n-1}$ with the same coefficients, and $e_{\max}(W_n)\le e_{\max}(W_{n-1})$; (iii) for odd $n$ at most one piece lies inside $\{x_i=1\}$, and if one does the other coefficients are those of a rank-attaining decomposition of $W_{n-1}$; (iv) $e_{\max}(W_n)\le e_{\max}(W_{n-2})+2$ for all $n$, hence $e_{\max}(W_n)\le n$; (v) $e_{\max}(W_n)\le2$ for $n\le6$.

## Description

Ground truth for [[S0056]]/[[S0057]] on the one family whose rank is known exactly ([[S0030]]). (ii),(iii) are counting of restricted pieces ($Z$-restrictions keep coefficients); (iv) is the $X$-projection of round 3 (Lemma A/B) with the projection factors of route 06, lossy by $2$ because the projected target carries a factor $\frac12$; (v) uses [[S0183]] and the fact that the exceptional rank-3 configurations need $E_n$ to be a level set of a quadratic on a flat of dimension $\ge n-2$, which the sizes of such level sets exclude. The conjecture that $2$ is the bound for all $n$ is [[S0186]].

Referee notes (round 29 route 24). (i) For $n=3$ the depth-$2$ rank-attaining decomposition is the sieve pair $W_3=\frac12(1+(-1)^{e_2})\mathbf 1_{O_3}$; the $W_4$ block applies for $n\ge4$. (iv) is for $n\ge3$ ($e_{\max}(W_1)=e_{\max}(W_2)=0$); it uses round 3 Lemma B ([[S0030]]'s proof) with $u_l\in\mu_4\cdot\{1,\frac{1+i}2,\frac12\}$, and when only one piece has positive dimension the other coefficients are integral (not necessarily units). (v) uses [[S0180]] for $n=3,4$, the shapes of [[S0184]], and the finer case list in the proof of [[S0183]] (presented depth $\ge3$ only in (b') with ratio constant off $A_3$, (T1), (T2)), which is recorded in S0183's Description but not in its Statement.

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` section 4 (4.1, Props 4.2-4.4).

Referee: `attacks/round29-depth/24-referee-r25-05.md` (section S0185).

## History

- 2026-10-02 created in round 25 by agent 05.
- 2026-10-10 refereed Correct after fixes by round 29 route 24 (`attacks/round29-depth/24-referee-r25-05.md`): (i)-(v) re-derived, including the $X$-projection step of (iv) and the level-set size count of (v). Fixes: `uses` gains S0180, S0184; Description notes on the $n=3$ example, the range $n\ge3$ of (iv), and the dependence of (v) on the proof of S0183. Statement unchanged. Status set to refereed.
- 2026-10-30 Edge S0110 dropped: (i) is explicit and (v) uses S0180, S0183, S0184; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N59.md`): Minor. Four slips repaired: $n=3$ in (i), "units" for "integral" in (iv), range of (iv), "$\ge16$ points" at $n=5$. Lemma B chain and (v) size counts re-derived. |
- 2026-10-31 Per attacks/round36-referee/referee-N59.md, part (iv) uses the factors $u_l$ of route 06 Lemma 1.1 and parts (ii)-(iv) use Cor 1.2.
- 2026-10-31 Edge S0183 re-pointed to S4220: (v) uses the bound and the finer case list, both standing there; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
