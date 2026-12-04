---
id: S45782
aliases: [S45782]
kind: conjecture
title: Conj NW_K - for every K there is gamma_K < 1/2 with at most C_K^w 2^(gamma_K w n) codewords of weight w <= K n in RM(3,n)-perp
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S45540-doubling
uses: []
related: [S45540, S45780, S45781, S45783, S45543]
proofs: []
referees: []
superseded_by:
tags: [reed-muller, coding-theory, phase-state, open]
lean:
statement_sha: 53a1946e479fd12a
---

## Statement

Let $N_w(n)$ be the number of $w$-element sets $S\subseteq\mathbb F_2^n$ with $\sum_{x\in S}f(x)=0$ for every $f:\mathbb F_2^n\to\mathbb F_2$ of degree at most $3$ (the codewords of weight $w$ in $\mathrm{RM}(3,n)^\perp$). Conjecture NW_K: for every $K\ge1$ there are $\gamma_K<1/2$ and $C_K\ge1$ such that $N_w(n)\le C_K^w2^{\gamma_Kwn}$ for all $n\ge1$ and all $1\le w\le Kn$.

## Description

**Why this form.** NW ([[S45540]]) asked for one $\gamma$ for all $K$ and is false ([[S45781]]). Doubling ([[S45780]]) forces $\gamma_K\ge\frac12-\frac1{2K}$ for integer $K\ge12$. NW_K allows exactly that.

**Use.** NW_K implies RCF1 ([[S45543]]), by [[S45783]]: the moment reduction needs the bound only at the one value $K=3/\epsilon^2$ for each $\epsilon$.

**Constraints.**
- $\gamma_K\ge5/16$ for every $K\ge1$, from the $\Theta(2^{5n})$ affine 4-flats.
- $\gamma_K\ge\frac12-\frac1{2K}$ for integer $K\ge12$, from [[S45780]].
- Natural guess: $\gamma_K=\frac12-\Theta(1/K)$. Exponent $\frac12$ per point is what the pairs $\{x,x+t\}$ with free $x$ cost.

## Evidence

Open. No upper bound of this form is known at weights linear in $n$. See the README of `attacks/auto-S45540-dual-reed-muller-low-weight` for the attempts on NW.

## History

- 2026-12-03 stated by agent D (claim S45540, PR 175, run 33), as the corrected form of [[S45540]].
