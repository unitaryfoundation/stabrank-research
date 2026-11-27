---
id: S1121
aliases: [S1121]
kind: theorem
title: depth-energy inequality at the second layer - sum_l ((min(d_l, a_N + 2 + delta_l) + 1)^2 + 1) >= n(n-1)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S1120]
assumes: []
concludes: []
related: [S0620, S0311, S0338, S0634, S1122, S1123]
proofs: [attacks/round29-depth/26-second-layer-exact.md]
referees: [attacks/round29-depth/28-referee-26.md]
superseded_by:
tags: [exact, 2-adic, Dicke, second-layer, depth]
lean:
statement_sha: 4966205953822d8a
---

## Statement

Let $n\ge2$, $N=\binom n2$, $a=\lceil\log_2N\rceil$. For every exact decomposition $\mathbf 1_{\Lambda_2}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ as in [[S1120]] (all $b_l\ne0$, $d_l=\dim A_l$, $\delta_l=\max(0,-v_\varpi(b_l))$),
$$\sum_{l\le M}\Big(\big(\min(d_l,\ a+2+\delta_l)+1\big)^2+1\Big)\ \ge\ n(n-1),$$
and hence $\sum_l\delta_l(\delta_l+2a+6)\ge n(n-1)-M\big((a+3)^2+1\big)$.

## Description

This is [[S1120]] at $k=2$, using $2D_2(T)=T^2+T+2\le(T+1)^2+1$. [[S0620]] bounds only the largest depth, $\max_l\delta_l\ge n/\sqrt{2M}-O(\log n)$. This bound is additive over the pieces. Quantitatively (Cauchy-Schwarz $\sum\delta_l\le\sqrt{M\sum\delta_l^2}$ and $a\le2\log_2n$): if $M\le n^2/(3\log_2n)^2$ then $\sum\delta_l^2\ge(\frac19-o(1))n^2$, and if $M=o(n^2/\log^2n)$ then $\sum\delta_l^2\ge(1-o(1))n^2$. Piece $l$ contributes at most $(d_l+1)^2+1$, so depth counts only on pieces that are also large.

Two shapes satisfy it: about $n^{1+\epsilon}$ pieces of depth and dimension $n^{(1-\epsilon)/2}$, or a few pieces of depth about $n$. So a superlinear $\chi(D^n_2)$ follows from any law that bounds the depth energy of some decomposition of the layer by $M^{1+\theta}$ with $\theta<1$ ([[S1123]]); such a law can only be target-specific (see [[S1124]]). Equality holds for point masses ($M=N$, all $d_l=\delta_l=0$). The sieve pair of $D^5_2$ uses only part of it.

## Evidence

`attacks/round29-depth/26-second-layer-exact.md` Section 2, Corollary 2.2.

## History

- 2026-10-10 created in round 29 by route 26.
- 2026-10-10 refereed Correct by round 29 route 28 (`attacks/round29-depth/28-referee-26.md` §2: $T_l=a+2+\delta_l$, $2D_2(T)\le(T+1)^2+1$, expansion checked). Description fixed before first build: "$\approx n^2$" made quantitative, "equality up to constants" corrected to equality, the $d_l\ge\delta_l$ sentence rephrased. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
