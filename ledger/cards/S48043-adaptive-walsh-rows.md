---
id: S48043
aliases: [S48043]
kind: theorem
title: "Removing the first remaining character at each step improves the sampling bound at every list size"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S48042-adaptive-sampling
uses: [S0001, S0040, S41670]
assumes: []
concludes: []
related: [S48042, S41671]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 73c36bf032a10692
---

## Statement

Put $F=\cos^2(\pi/8)$, $\xi=1/F$, $Z=\xi^n-1$, $a=(1-\delta^2)/\delta^2$ and $t=3-2\sqrt2$. Let $L$ be a power of two with $1<L\le2^n$. For $1\le s\le n$ set $V_s=\sum_{j=1}^s\binom nj$, $d_s=t^s-\mathbf1_{s<n}t^{s+1}$ and
$$
 S_L=\sum_{s=1}^n d_s\max\left(0,\max_{m\in\mathbb Z,\,m\ge3}
 \left\{V_s-\frac{V_s(V_s+1)}{mL}-\frac{(m-3)L}4\right\}\right).
$$
At Euclidean error $0<\delta<1$ we have $\chi_\delta(T^{\otimes n})\le R_n(\delta)\le R$ for every integer $1\le R\le L$ satisfying $R\ge a(Z-(R-1)S_L/(L-1))$, where $R_n$ is as in [[S48042]].

## Description

NORM-BASED. A random row conditioned to kill a shortest vector leaves each other vector with probability one half. A second moment bound for each ball gives a common bound for the weighted sum. Sample a sublist without replacement to handle intermediate sizes.

## Evidence

Sections 1–3, equations (1)–(5). The verifier tests all possible pivots and radii for kernels on up to four bits.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
