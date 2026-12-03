---
id: S43703
aliases: [S43703]
kind: computation
title: Orbit census n <= 5 (numerical) - SA_T holds on every permutation-orbit span, but the orbit weight d ||Pi_sym s||^2 drops to 0.875 at n = 4
status: proved
date: 2026-12-02
round: attacks/auto-S42940-symmetric-capture
uses: [S0040]
assumes: []
concludes: []
related: [S42940, S43701, S41819, S43702]
proofs: [attacks/auto-S42940-symmetric-capture/README.md#04-census, attacks/auto-S42940-symmetric-capture/orbit_weight.py]
referees: []
superseded_by:
tags: [T-state, capture, symmetric-subspace, computation]
lean:
statement_sha: e586ac702df2f935
---

## Statement

For an $n$-qubit stabilizer state $s$ let $W_s=\mathrm{span}\{\pi s:\pi\in S_n\}$, $d_s=\dim W_s$, $w_s=\|\Pi_{\rm sym}s\|^2$, and $F=\cos^2(\pi/8)$. In a floating-point census of all stabilizer states for $n\le5$, in which $d_s$ is the numerical rank (tolerance $10^{-7}$) of the $n!$ permuted copies and values are printed to six decimals:
1. For every $n\le5$ and every $s$ with $w_s>0$, the computed $\|P_{W_s}|T\rangle^{\otimes n}\|^2/(F^nd_s)$ is at most $1.000000$.
2. For $n\in\{1,2,3,5\}$, every $s$ with $w_s>0$ has computed $d_sw_s\ge1-10^{-9}$.
3. For $n=4$, there are $4$-qubit stabilizer states $s$ with $w_s>0$ and $d_sw_s<1$: $864$ states fall below $1-10^{-9}$. The computed minimum of $d_sw_s$ is $0.875000$, attained at states with $d_s=7$.

## Description

Corrected version of [[S43702]], whose part 3 omitted $w_s>0$. The census streams $6$, $60$, $1080$, $36720$ and $2423520$ states (every stabilizer state once up to phase, never stored).

Part 3 is the negative result. The orbit weight inequality $d\|\Pi_{\rm sym}s\|^2\ge1$ would give SA_T ([[S41673]]) on orbit spans at once (Lemma 5 of the round). It fails at $n=4$, so any proof of SA_T on orbit spans must use the overlap with $T^{\otimes n}$. Part 1 is covered exactly by [[S41819]]. The polynomial bound on orbit spans is [[S43701]].

## Evidence

`attacks/auto-S42940-symmetric-capture/README.md#04-census`, script `attacks/auto-S42940-symmetric-capture/orbit_weight.py` (run with argument 5). The referee audit of the script (by reading) is in `attacks/auto-S42940-symmetric-capture/referees.md#01-referee-s43700-s43702`, under S43702.

## History

- 2026-12-02 written by agent D (claim PR #120) to supersede [[S43702]], with the referee's fixes applied.
