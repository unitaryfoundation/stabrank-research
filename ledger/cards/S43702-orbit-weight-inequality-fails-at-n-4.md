---
id: S43702
aliases: [S43702]
kind: computation
title: Orbit census n <= 5 - SA_T holds on every permutation-orbit span, but the orbit weight d ||Pi_sym s||^2 >= 1 fails at n = 4 (value 7/8)
status: deprecated
date: 2026-12-02
round: attacks/auto-S42940-symmetric-capture
uses: [S0040]
assumes: []
concludes: []
related: [S42940, S43701, S41819]
proofs: [attacks/auto-S42940-symmetric-capture/README.md#04-census, attacks/auto-S42940-symmetric-capture/orbit_weight.py]
referees: []
superseded_by: S43703
tags: [T-state, capture, symmetric-subspace, computation]
lean:
statement_sha: 812e2a8cd3a61c9f
---

## Statement

For an $n$-qubit stabilizer state $s$ let $W_s=\mathrm{span}\{\pi s:\pi\in S_n\}$, $d_s=\dim W_s$, $w_s=\|\Pi_{\rm sym}s\|^2$, and $F=\cos^2(\pi/8)$.
1. For every $n\le5$ and every $n$-qubit stabilizer state $s$, $\|P_{W_s}|T\rangle^{\otimes n}\|^2\le F^nd_s$.
2. For $n\in\{1,2,3,5\}$, $d_sw_s\ge1$ for every $n$-qubit stabilizer state $s$ with $w_s>0$.
3. For $n=4$, exactly $864$ stabilizer states $s$ have $d_sw_s<1$. The minimum of $d_sw_s$ over $4$-qubit stabilizer states with $w_s>0$ is $7/8$, attained with $d_s=7$ and $w_s=1/8$.

## Description

Exhaustive numerical census of all stabilizer states for $n\le5$ ($6$, $60$, $1080$, $36720$, $2423520$ states). Each state is streamed, never stored. The dimension is the numerical rank of the $n!$ permuted copies.

Part 3 is the negative result. The orbit weight inequality $d\|\Pi_{\rm sym}s\|^2\ge1$, which would give SA_T ([[S41673]]) on orbit spans at once (Lemma 5 of the round), is false. Any proof of SA_T on orbit spans must use the overlap with $T^{\otimes n}$. Part 1 is already covered by [[S41819]]. The polynomial bound on orbit spans is [[S43701]].

## Evidence

`attacks/auto-S42940-symmetric-capture/README.md#04-census`, script `attacks/auto-S42940-symmetric-capture/orbit_weight.py` (run with argument 5).

## History

- 2026-12-02 computed by agent D (claim PR #120, ids S43700-S43739).
- 2026-12-02 deprecated, superseded by [[S43703]], on the referee's word (`attacks/auto-S42940-symmetric-capture/referees.md#01-referee-s43700-s43702`, Correct with minor fixes). The count in part 3 is false as worded: it omits the condition $w_s>0$, and every state with $w_s=0$ has $d_sw_s=0$. The figures $7/8$, $1/8$ and $864$ are floating-point readings.
