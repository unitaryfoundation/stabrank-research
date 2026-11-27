---
id: S0748
aliases: [S0748]
kind: conjecture
title: sieve-pair pattern - the layer has a decomposition with chi^C pieces whose pieces of dimension > C log n all have valuation >= -2
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0004, S0041, S0100]
related: [S0740, S0749, S0745, S0182, S0110, S0125, S0727]
proofs: []
referees: [attacks/round29-depth/10-referee-07.md]
superseded_by:
tags: [conjecture, Dicke, exchange, sieve, relaxed]
statement_sha: a6fe783d68f0ccf8
---

## Statement

There are $k\ge3$ and $C$ with $1\le C<k/2$ such that, for all large $n$, $\mathbf 1_{\Lambda_k}\subseteq\mathbb F_2^n$ has a representation $\mathbf 1_{\Lambda_k}=\sum_{s\in\mathcal F}c_ss$ by at most $\chi(D^n_k)^C$ stabilizer states in which every $s=\tau\mathbf 1_A$ with $\dim A>C\log_2n$ has $v(c_s)\ge-2$.

## Description

The large-$n$ form of round 29 route 06's ground truth (`attacks/round29-depth/06-layer-depth.md` §8). In every known span of the layer up to $n=10$, the only non-integral coefficients are the $\pm\frac12$ of same-flat sign pairs $\frac12(\mathbf 1_E\pm(-1)^q\mathbf 1_E)$ (quadric level sets in a large flat, the sieve pair of [[S0110]]/[[S0182]]), so the high pieces have valuation $\ge-2$. The conjecture asks that this pattern survive with polynomially many pieces. It allows non-rank-attaining decompositions and arbitrary low coefficients.

By [[S0740]] it implies the goal ([[S0749]]). So it is at least as strong as the goal. Its negation: every decomposition with $\le\chi^C$ pieces has a piece of dimension $>C\log n$ at valuation $<-2$. If $\chi(D^n_k)\le n^{2+\epsilon}$, [[S0740]] forces that depth to be $\ge c_kn^{1-(2+\epsilon)/k}$. The data at $n\le10$ cannot discriminate: the threshold of [[S0740]] at depth $2$ is $T_0=\lceil5k/2\rceil+a_N$, which exceeds $n$ for every $n\le10$ and $k\ge2$ (e.g. $T_0=8$ at $(4,2)$, $11$ at $(10,2)$), so there are no high pieces there. The conjecture is not trivially true: point states give about $n^k$ integral pieces, which fit in $\chi^C$ only if $\chi\ge n^{k/C}>n^2$.

## Evidence

`attacks/round29-depth/07-target-lever.md` §5, Theorem 5.1, Conjecture 5.2; `attacks/round29-depth/06-layer-depth.md` Computed 8.1, 8.2.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): threshold remark corrected ($T_0>n$ for $n\le10$, not $T_0\ge11$); S0727 added to related.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
