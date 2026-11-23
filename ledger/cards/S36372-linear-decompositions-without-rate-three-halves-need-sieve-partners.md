---
id: S36372
aliases: [S36372]
kind: theorem
title: linear-size decompositions of W_a x W_b without a Pauli fixing three terms have a sieve-type partner of the top term - overlap of codimension at most log2 K + 4 and relative deficiency at least s - log2 K - 4
status: refereed
priority: high
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S36371]
assumes: []
concludes: []
related: [S36171, S36172, S36173, S35860, S4440, S36373]
proofs: [attacks/round54-second-layer/18-rate-one-adversary.md]
referees: [attacks/round54-second-layer/20-referee-18.md]
superseded_by:
tags: [W-state, product, alignment, sieve, barrier, second-layer]
lean:
statement_sha: 6efdce7261f0fcd9
---

## Statement

Let $\sum_{u\in T}c_uu=W_a\otimes W_b$ with $T$ a set of $K$ pairwise non-proportional stabilizer states and all $c_u\ne0$ (blocks $B_1,B_2$ of sizes $a,b$). Let $t\in T$ have maximal support dimension, let $B$ be a block with $p=\dim\pi_B(A_t)$ maximal, and $s=\lceil(p-1)/3\rceil$. Then $p\ge\frac12\big(\max(a\lceil b/2\rceil,b\lceil a/2\rceil)/K-1\big)$. If moreover $p\ge7$, $s\ge\lceil\log_2K\rceil+4$, and no Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes three elements of $T$, then, with the notation of [[S36371]], some $u\in T\setminus\{t\}$ meeting $A_t\cap\{x:|x_B|\ge2\}$ satisfies $\mathrm{cd}_u\le\log_2K+4$ and $\delta_u\ge s-\log_2K-4$.

## Description

Structural reason why a decomposition with only rate-one moves is hard to build. For $a=b=m$ and $K\le Cm$: $s\ge\frac m{12C}-1$, so either a group move of rate $\frac32$ exists ([[S36172]]), or the top term has a partner that agrees with it in support up to $O(\log m)$ codimension but differs from it by a relative phase whose invariance group has codimension $\Omega(m)$ in the overlap. That is the shape of the sieve pair of the layer-1 web ([[S35860]]: $\frac12\mathbf 1_{\rm Odd}$ and $-\frac i2S^{\otimes m}\mathbf 1_{\rm Odd}$). All aligned mechanisms (cuts, carving, padding, staircases, flat partitions, block webs) are excluded. Proof: block reach on both blocks (each $e_i$ of a block needs $\lceil b/2\rceil$ supports, [[S0030]]; a flat of projected dimension $d$ holds $\le d+1$ of them) gives the bound on $p$ via $d_t\le d^{B_1}_t+d^{B_2}_t$; then [[S36371]](iii) with $\delta_0=s-4-\lceil\log_2K\rceil$ and $|R|\le K$. A positive answer to the $W$-product analogue of [[S4440]] (relative quadratic parts of large overlaps are small) would give rate-$\frac32$ moves at every top term, but its local form is false (the sieve pair).

## Evidence

`attacks/round54-second-layer/18-rate-one-adversary.md`, Section 1.3 (Corollary 3 and Reading).

## History

- 2026-11-22 created in round 54 (wave 3) by line 18.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/20-referee-18.md (fixes listed there).
