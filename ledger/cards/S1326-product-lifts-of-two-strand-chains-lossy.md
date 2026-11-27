---
id: S1326
aliases: [S1326]
kind: computation
title: product one-ancilla 0/1 lifts of two-strand chain spans with L <= 3 lose at least (M-2)/2 ranks
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0662, S0663, S0921, S0924, S1320, S1321]
assumes: []
concludes: []
related: [S1322, S1329, S1330, S0925]
proofs: [attacks/round29-depth/36-unit-tower-growth.md, scripts/r29_36_pairs.py]
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [computation, chain, contraction, lift, 0/1-target, round29]
lean:
statement_sha: 9433914af0dd54f9
---

## Statement

For the random non-degenerate two-strand chains ([[S0662]]) built by `scripts/r29_03_halving.py` with $(m,L)=(4,1)$ (seeds $1,2,3$, $M=6$), $(5,2)$ (seeds $1,2,3$, $M=10$) and $(6,3)$ (seeds $1,2$, $M=14$): for every pair of distinct nonzero $0/1$ vectors $a\ne b$ of $V$ (as enumerated by route 16's search, [[S0924]]) and every $\varphi_1\in\mu_4$ such that $\tilde t=|0\rangle a+|1\rangle b$ is a combination of $M$ product states $f_l\otimes s_l$ (coefficient vectors $\mu_4$-compatible) and every coefficient of $c=a+\varphi_1b$ is nonzero, route 16's blockwise upper bound satisfies $\chi(c)\le\mathrm{UB}(c)\le(M+2)/2<M$. All such pairs have $e^{\min}(V,c)=a_{\max}(V)-1$ (odd). (For $a=b$, $a=0$ or $b=0$, $c$ is a multiple of one $0/1$ vector of $V$ and $\chi(c)\le(M+2)/2$ by [[S0921]].)

## Description

The simplest lifts of the deep integral vectors of [[S0663]] keep the slices inside $V$; they all lose about half of the rank, so none is lossless ([[S1321]]) and none gives a lower bound on $A_{01}$. Whether they threaten [[S0925]] is not decided (referee, route 46): the product span $\tilde V$ has $e^{\min}(\tilde V,\tilde t)\ge e^{\min}(V,c)=a_{\max}-1$ by [[S1320]](2) whatever the ranks, and it is rank-attaining iff $\chi(\tilde t)=M$, while only $\chi(\tilde t)\le\chi(a)+\chi(b)\le M+2$ is known ([[S0921]]). Numbers: full-coefficient pairs $80,48,24$ ($L=1$), $288$ each ($L=2$, profile of $(e,\mathrm{UB})$ for seed 1: $(5,3)^{24},(5,4)^{72},(5,5)^{120},(5,6)^{72}$), $1568$ and $480$ ($L=3$, all depth $7$, $\mathrm{UB}\le8$). The exclusion uses only upper bounds on $\chi(c)$, so it is rigorous given the enumeration of the $0/1$ vectors (floating meet in the middle of route 16, `zero_one_hits`) and the floating compatibility test; depths are exact Smith forms. Non-product one-ancilla lifts ([[S1329]] cases 2 to 4 with non-constant data) are not covered ([[S1330]]).

## Evidence

- `uv run --with numpy python scripts/r29_36_pairs.py 4 1 1 3`; `uv run --with numpy python scripts/r29_36_pairs.py 5 2 1 3`.
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_36_pairs.py 6 3 1 2` (log `attacks/round29-depth/logs/r29_36_pairs_L3.log`).

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed Correct after fixes by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 7): script logic and the $L=3$ log checked (the $L=1,2$ runs have no log). Statement fixed before first build: old "for every pair of $0/1$ vectors $a,b\in V$", new "for every pair of distinct nonzero $0/1$ vectors $a\ne b$ of $V$ (as enumerated by route 16's search, [[S0924]])", plus the parenthesis covering $a=b$, $a=0$, $b=0$ by [[S0921]] (the script loops over $i<j$ only). Description: "none threatens [[S0925]]" replaced by the open rank question for $\tilde t$. `uses` gains S0921, S0924. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
