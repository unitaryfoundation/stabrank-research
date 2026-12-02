---
id: S41805
aliases: [S41805]
kind: lemma
title: Compressing Bell labels with at most 2k+1 linear hashes
status: refereed
priority: normal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S41561, S41804]
related: [S41802, S41806]
proofs: [attacks/round65-exponent/exponent-proof.md#s41805-linear-hashes-shorten-the-label-register]
referees: [attacks/auto-S41807-referee-partial-swap-chain/04-referee-S41805.md]
tags: [T-state, lower-bound, asymptotic-spectrum, stabilizer-map, round65]
statement_sha: f6a6c564c410e440
---

## Statement

In [[S41804]] take $r=\dim H$ and a character whose label set $\mathcal S$ has $1\le|\mathcal S|\le 2^{2k-r}$. Put $\ell=2k-r+1$ and $U=\sum_{v\in\mathcal S}|B_v\rangle_{AB}|v\rangle_C$. There exist at most $2k+1$ binary linear hashes $h:\mathbb F_2^{2k}\to\mathbb F_2^\ell$ such that the tensors

$$
V_h=\sum_{v\in\mathcal S}t_v |B_v\rangle_{AB}|h(v)\rangle_C
$$

have register widths $(k,k,\ell)$ and are each preparable, up to nonzero scalar, from the same number $m(2K+L)$ of magic states by a postselected stabilizer circuit. For every tripartite spectral point $F$ of [[S41561]], one of those hashes satisfies

$$
\log_2 F(V_h)\ \ge\ \log_2 F(U)-\log_2(2k+1).
$$

## Description

Choose a uniformly random binary linear hash. For a fixed $v\in\mathcal S$, the probability that another sector label shares its bucket is at most $(|\mathcal S|-1)2^{-\ell}<1/2$. The union bound over at most $2^{2k}$ labels gives positive probability that $2k+1$ independent hashes isolate every label at least once. Compute a hash in a fresh register using CNOTs and postselect the old label register onto all-plus to prepare its $V_h$.

Assign each $v$ to a hash that isolates it. For each hash, a linear map on its third register sends the assigned singleton buckets to $t_v^{-1}|v\rangle$ and the other buckets to zero. Summing these images gives $U$ exactly. Monotonicity under local linear maps and subadditivity give $F(U)\le\sum_h F(V_h)$. The inverse phases enter this spectral comparison only. Stabilizer rank is later measured on a physically prepared $V_h$.

## Evidence

`attacks/round65-exponent/exponent-proof.md` gives the isolation argument and reconstruction of $U$.

## History

- 2026-11-27 Recorded the compression step with an explicit count of hashes.
- 2026-12-02 referee (`attacks/auto-S41807-referee-partial-swap-chain/04-referee-S41805.md`, fresh-context subagent, agent B's pull request 21): Correct. Minor: the proof file reuses $K$ for $|\mathcal S|$; the argument uses only monotonicity and subadditivity, so the inequality holds for spectral points on any set of parties containing $A,B,C$. Status set to refereed.
