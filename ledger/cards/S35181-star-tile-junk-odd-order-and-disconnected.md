---
id: S35181
aliases: [S35181]
kind: theorem
title: star-tile junk - rank exactly (m+1)/2 for connected Gamma of odd order m; for disconnected Gamma c >= ceil((M-2b)/2), so k=3 star tiles and k=2 star tiles with at most 8 odd components cost at least 1/15 and 19/120
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0030, S35122, S35180]
related: [S35120, S34761, S34762, S34764]
proofs: [attacks/round52-first-rungs/numerics/NC4-referee.md]
referees: []
superseded_by:
tags: [Dicke, layer-constant, upper-bound, tiling, junk]
lean:
statement_sha: 0a80acb44e35b39d
---

## Statement

Let $\Gamma$ be a loopless $(k+4)$-regular multigraph with edge multiplicities $\le k-1$, in the star-tile notation of [[S35122]]: coordinates are the edges, $B_v$ is the star of $v$, $H_\Gamma=\bigcup_v\binom{B_v}k$ and $c(\Gamma)=\chi\big(\sum_v|\mathbf 1_{B_v}\rangle\big)$. Say $\Gamma$ has $M$ vertices, $e$ components of even order and $o$ of odd order, and put $b=e+\max(o-1,0)$. Then:
(a) if $\Gamma$ is connected of odd order $m$, $c(\Gamma)=\frac{m+1}2$;
(b) in general $c(\Gamma)\ge\lceil\frac{M-2b}2\rceil$;
(c) the star-tile cost satisfies $(2M+c(\Gamma))/|H_\Gamma|\ge\frac1{15}$ for every such $\Gamma$ with $k=3$, and $\ge\frac{19}{120}$ for $k=2$ whenever $o\le8$.

## Description

The junk $J_i$ of a component $\Gamma_i$ spans the cut space of $\Gamma_i$, of dimension $m_i-1$. The spans of different components lie on disjoint coordinates, so the linear relations among $J$ are exactly the sums of whole components. (a): for odd $m$ the only relation has odd size, so $J$ is affinely independent, and [[S35180]] gives $\lceil m/2\rceil$. (b): within each component the values of a functional on $J_i$ can be any 0/1 assignment with an even number of ones. So one hyperplane can remove exactly two junk points from each even component and from all but one odd component. The rest is affinely independent; apply [[S35180]]. (c): $|H_\Gamma|=M\binom{k+4}k$. For $k=2$, (b) gives ratio $\ge\frac16-\frac b{15M}$, and $b\le M/8$ because $M\ge8e+7o$ and $o\le8$. For $k=3$, $7m_i$ even forces $o=0$, $m_i\ge6$ and $b=r\le M/6$, so the ratio is $\ge\frac1{14}-\frac1{210}=\frac1{15}$.

Sharpens [[S35122]]: its odd-$m$ bound $\frac{m-1}2$ becomes exact, matching the search values $c_7\le4$, $c_9\le5$, $c_{11}\le6$. The clause "within star tiles" there now covers disconnected tiles, except with many odd components. Junk is not additive over components: a chain of planes along the 14-point zero-sum set gives $c(2K_7)=6<2c_7=8$.

OPEN. For $k=2$ with $o\ge9$ odd components the bound (b) allows ratios below $\frac{19}{120}$, down to $\frac{11}{70}$ as $o\to\infty$ for $oK_7$. For example $10K_7$ beats $\frac{19}{120}$ iff its junk (70 points, ten odd zero-sum 7-sets in a direct sum) has rank exactly the lower bound 26. Chains on pairs give 30. Is the junk rank of $oK_7$ at least $\frac{21}8o$, the threshold for beating $\frac{19}{120}$, for all $o$?

## Evidence

`attacks/round52-first-rungs/numerics/NC4-referee.md` Section 3; `numerics/nc4r_pg.py` (exhaustive restriction bounds 4, 3, 5, 6 for $K_7$, $K_8-M$, $K_9-C_9$, $2K_7$).

## History

- 2026-11-22 created in round 52 by the NC4 referee (fix card for S35122).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
