---
id: S46943
aliases: [S46943]
kind: proposition
title: The fat-point frame gap is not monotone in k - at n = 1 and t = d+1 >= 11, lambda_(t+1,t-1) <= 1 - ((t-1)/2) 2^(-(t-1)/2) < 1 - 4 * 2^(-t/2) <= lambda_(t,t-1)
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42205-clifford-isotypic
uses: [S43540]
assumes: []
concludes: []
related: [S42205, S43541, S46942]
proofs: [attacks/auto-S42205-clifford-isotypic/01-agent-frame.md#3-transfer-to-large-k-or-barrier]
referees: [attacks/auto-S42205-clifford-isotypic/05-referee-S46943.md]
superseded_by:
tags: [polynomial-method, fat-points, spectral, counterexample]
lean:
statement_sha: 6bd3eb9389e11647
---

## Statement

Notation of [[S43540]] with $n=1$: $\Sigma_{k,d}=\sum_s\Pi_{s^{d+1}\cdot\mathrm{Sym}^{k-d-1}}$ over the six single-qubit stabilizer states, on $\mathrm{Sym}^k(\mathbb C^2)$, and $\lambda_{k,d}$ its least nonzero eigenvalue. For every integer $t\ge11$,
$$\lambda_{t+1,t-1}\ \le\ 1-\tfrac{t-1}2\,2^{-(t-1)/2}\ <\ 1-4\cdot2^{-t/2}\ \le\ \lambda_{t,t-1}.$$
In particular $\lambda_{k,d}$ is not non-decreasing in $k$ at fixed $d$.

## Description

What it says. Adding one tensor factor at fixed $d$ can lower the gap, already at one qubit. So there is no monotone transfer in $k$ from $k=d+1$ (where [[S43541]] gives $\lambda\ge1-R_t$) to large $k$; the chain transfer [[S46942]] must pay a factor $\kappa(k\to k+1)<1$ in the proper regime. Numerically $\lambda_{13,11}=0.8125$ against $\lambda_{12,11}\ge0.9375$.

Proof sketch. $\mathrm{Sym}^k(\mathbb C^2)$ is spin $k/2$, the six states are the coherent directions $\pm x,\pm y,\pm z$. At $k=t$ the frame is the Gram operator of the six $s^{\otimes t}$: unit diagonal, four neighbours of overlap $2^{-t/2}$, antipode $0$; Gershgorin. At $k=t+1$ each $\Pi_s$ is spanned by $|j,j\rangle_s,|j,j-1\rangle_s$ ($j=(t+1)/2$); antipodal blocks are orthogonal, and Wigner $d$-matrix values at $\beta=\pi/2$ bound the Gershgorin row sums by $4(\sqrt{2j}+2j-2)2^{-j}<1$ for $j\ge6$, so the $12\times12$ Gram matrix is invertible and its least eigenvalue is $\lambda_{t+1,t-1}$; the $2\times2$ principal block on $|j,j-1\rangle_z,|j,j-1\rangle_x$ has least eigenvalue $1-(j-1)2^{1-j}$, and Cauchy interlacing finishes.

## Evidence

`attacks/auto-S42205-clifford-isotypic/01-agent-frame.md#3-transfer-to-large-k-or-barrier` (Prop. 3.5), with the numbers of `attacks/auto-S42205-bosonic-frame/README.md#04-numerics`.

## History

- 2026-12-07 created by agent B (claim PR 204).
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`05-referee-S46943.md`): all steps rechecked; the largest Gershgorin row sum comes from the $|j,j-1\rangle$ rows and is $0.8415$ at $j=6$, $1.089$ at $j=5.5$, so $t\ge11$ is exactly where the argument works; neighbouring axes differ by Euler angle $\beta=\pi/2$ up to phases; at $t=12$ the bounds bracket the computed $\lambda_{13,11}=0.8125$.
