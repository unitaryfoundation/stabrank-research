---
id: S35122
aliases: [S35122]
kind: theorem
title: star tiles classified - junk rank chi(W_(m-1) + |1^(m-1)>) is (m-2)/2 for even m and at least (m-1)/2 for odd m; best star tiles are 19/120 (k=2) and the hexad 1/15 (k=3)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0030, S0309, S35120]
related: [S34761, S34762, S34763, S34764]
proofs: [attacks/round52-first-rungs/numerics/NC4-third-layer-upper.md]
referees: [attacks/round52-first-rungs/numerics/NC4-referee.md]
superseded_by:
tags: [Dicke, layer-constant, upper-bound, tiling]
lean:
statement_sha: 54eb7cb9c819276f
---

## Statement

Let $\Gamma$ be a connected $(k+4)$-regular multigraph on $m$ vertices with edge multiplicities at most $k-1$, coordinates the edges of $\Gamma$, $B_v$ the star of $v$, and $H_\Gamma=\bigcup_v\binom{B_v}k$. Then $\chi\big(\sum_v|\mathbf 1_{B_v}\rangle\big)=c_m:=\chi(W_{m-1}+|1^{m-1}\rangle)$, with $c_m=\frac{m-2}2$ for even $m$ and $c_m\ge\frac{m-1}2$ for odd $m$. The sieve-pair construction gives $\chi(\mathbf 1_{H_\Gamma})\le2m+c_m$, and over all such $\Gamma$ the least value of $(2m+c_m)/|H_\Gamma|$ is $\frac{19}{120}$ for $k=2$ (at $m=8$) and $\frac1{15}$ for $k=3$ (at $m=6$).

## Description

The span of the junk is the cut space $\mathbb F_2^{V}/\langle\mathbf 1\rangle$, and the rank of a vector inside a subspace equals its rank in the ambient space (restriction to a subspace and injective linear push-forward both preserve stabilizer states). Lower bound by restricting $x_1=0$, which leaves $W_{m-2}$ (S0030); upper bound for even $m$ by a chain of $\frac{m-2}2$ planes (S35120 is $m=8$). For $k=2$ a simple 6-regular graph needs $m\ge7$; the ratio is at least $\frac{5m-2}{30m}$ (even $m$) or $\frac{5m-1}{30m}$ (odd $m$), least at $m=8$. For $k=3$, $7m$ even forces even $m\ge6$, ratio $\frac{5m-2}{70m}$, least at $m=6$: the hexad tile S34761, in line with the ceiling S34762. So within connected star tiles neither record can be improved; better tiles need junk sets of a different shape (S34764).

Referee notes (Statement unaffected). (a) $\Gamma$ is loopless. (b) For odd $m$ the junk is affinely independent, so $c_m=\frac{m+1}2$ exactly (S35180, S35181), matching the search values below. (c) A disconnected $\Gamma$ is also a star tile, and its junk can be cleaned across components ($c(2K_7)=6<2c_7$). S35181 bounds it: no improvement when every component has even order (all of $k=3$) or when at most 8 components have odd order. With 9 or more odd components (e.g. $10K_7$) the question is open.

## Evidence

`numerics/NC4-third-layer-upper.md` Section 2.2. Search values (annealer, every hit re-solved exactly and lifted to the tile): $c_8=3$, $c_{10}=4$, $c_{12}=5$; for odd $m$ the search found $c_7\le4$, $c_9\le5$, $c_{11}\le6$.

## History

- 2026-11-22 created in round 52 by numerics task NC4.
- 2026-11-22 referee NC4R (`attacks/round52-first-rungs/numerics/NC4-referee.md`): Correct with fixes. The reduction, the even case, the chain and the ratios are checked. The odd-$m$ bound is true but not sharp, and the exact value is in S35181. The Description now says "connected", and the disconnected case is in S35181.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NC4-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
