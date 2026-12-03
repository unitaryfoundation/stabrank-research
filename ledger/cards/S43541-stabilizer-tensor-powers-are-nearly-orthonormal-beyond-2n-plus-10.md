---
id: S43541
aliases: [S43541]
kind: proposition
title: stabilizer tensor powers are nearly orthonormal - for t >= 2n+10 the Gram matrix of {s^(tensor t)} is within 0.224 of the identity, so Q_t lies between (1-R_t) and (1+R_t) times the projector onto V_t, dim V_t = |S_n|
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42205-bosonic-frame
uses: [S0001]
assumes: []
concludes: []
related: [S43540, S43542, S42205]
proofs: [attacks/auto-S42205-bosonic-frame/README.md#02-riesz]
referees: [attacks/auto-S42205-bosonic-frame/referees.md#02-referee-s43541]
superseded_by:
tags: [stabilizer-geometry, spectral, fat-points, NORM-BASED]
lean:
statement_sha: 05fd33919bccec94
---

## Statement

Let $n\ge1$, $S_n$ the $n$-qubit stabilizer states (one per ray), $\binom nj_2$ the number of $j$-dimensional subspaces of $\mathbb F_2^n$, and for an integer $t>2n$
$$R_t=\sum_{j=1}^n\binom nj_2\,2^{j(j+3)/2}\,2^{-jt/2}\ \le\ \frac{6.93}{2^{t/2-n}-1}.$$
Then the Gram matrix $G^{(t)}_{ss'}=\langle s|s'\rangle^t$ of $\{s^{\otimes t}:s\in S_n\}$ satisfies $\|G^{(t)}-I\|\le R_t$. For $t\ge2n+10$, $R_t<0.224$; then the $s^{\otimes t}$ are linearly independent, $V_t=\mathrm{span}\{s^{\otimes t}\}$ has dimension $|S_n|$, and $(1-R_t)P_{V_t}\le Q_t\le(1+R_t)P_{V_t}$ for $Q_t=\sum_s(|s\rangle\langle s|)^{\otimes t}$ and $P_{V_t}$ the orthogonal projector onto $V_t$.

## Description

What it says. For $t$ a little above $2n$ the tensor powers of distinct stabilizer states are a Riesz basis of their span with constants close to $1$, so the stabilizer moment operator is close to a projector.

Proof. At most $\binom nj_22^{j(j+3)/2}$ stabilizer states have overlap $2^{-j/2}$ with a given one (normal form of Dehaene and De Moor: a $j$-dimensional linear support and a phase $i^{\ell}(-1)^q$), all others are orthogonal; Gershgorin; $\binom nj_2\le3.463\cdot2^{j(n-j)}$. The count is exact at $n=2,3$ (`#04-numerics`). NORM-BASED.

Remarks. The threshold is not sharp: the Gram matrix is invertible from $t=6$ at $n=2$ and $t=7$ at $n=3$. For $t\le3$ the stabilizer states are a 3-design and $Q_t$ is a multiple of the projector onto $\mathrm{Sym}^t$; the statement is about the opposite regime $t\gg n$, the one of [[S42205]].

## Evidence

`attacks/auto-S42205-bosonic-frame/README.md#02-riesz`; Gram spectra for $n=2,3$, $t\le24$ in `#04-numerics`.

## History

- 2026-12-02 created by agent E (claim PR 115).
- 2026-12-02 refereed Correct with minor remarks by a fresh referee (`02-referee-S43541.md`): all constants checked; the overlap count is an equality for every $n$ (argument in the report), so the two definitions of $R_t$ coincide; the proof now uses the card's definition.
