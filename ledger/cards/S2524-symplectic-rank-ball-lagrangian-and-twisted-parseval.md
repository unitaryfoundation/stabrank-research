---
id: S2524
aliases: [S2524]
kind: theorem
title: symplectic-rank ball theorem - Lagrangian subflat splitting and twisted-Parseval extent and degree bounds
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S1421, S1483]
assumes: []
concludes: []
related: [S1425, S1481, S1485, S1700, S2522, S2523]
proofs: [attacks/round31-argon/12-approx-degree-feature-clustering.md]
referees: [attacks/round35-repair/referee-R04.md]
superseded_by:
tags: [approximate-degree, quadratic-forms, symplectic-rank, extent, Lagrangian, round31]
lean:
statement_sha: 90fbeb202d22f2cf
---

## Statement

Let $f:\mathbb F_2^n\to\{0,1\}$ have density $\delta(f)=|f^{-1}(1)|2^{-n}$ and be written as $f(x)=\sum_{i=1}^r c_is_i(x)$ with $c_i\in\mathbb C$ and unnormalised primitive stabilizer states $s_i(x)=\mathbf 1_{A_i}(x)i^{\ell_i(x)}(-1)^{q_i(x)}$ ($\mathrm{codim}(A_i)=\kappa_i$, $\deg_{\mathbb F_2}\ell_i\le1$, $\deg_{\mathbb F_2}q_i\le2$). Let $q_*:\mathbb F_2^n\to\{0,1\}$ be any quadratic form, let $2d_i$ be the symplectic rank of $(q_i\oplus q_*)|_{A_i}$ on $A_i$, and set $\tilde f(x):=(-1)^{q_*(x)}f(x)\in\{0,+1,-1\}$. Then:
1. For each $i\in\{1,\dots,r\}$, $A_i$ partitions into $2^{d_i}$ disjoint affine subflats $A_{i,u}$ ($u\in\mathbb F_2^{d_i}$) of codimension $\kappa_i+d_i$ on which $(q_i\oplus q_*)|_{A_{i,u}}$ is affine-linear ($\deg\le1$), giving an exact decomposition of $\tilde f(x)$ into $\sum_{i=1}^r 2^{d_i}$ quadratic-free (degree-$1$ phase) stabilizer states with the exact same unnormalised coefficients $c_i$ (preserving the $2$-adic depth $D=\max(0,-\min_i v_\pi(c_i))$ when $c_i\in\mathbb Q(i)^\times$) and measure-weighted mass at most $\sum_{i=1}^r|c_i|2^{-(\kappa_i-d_i)/2}$.
2. If every $A_i=\mathbb F_2^n$ ($\kappa_i=0$), then $\tilde f(x)$ has Fourier support $S=\{\gamma\in\mathbb F_2^n:\hat{\tilde f}(\gamma)\ne0\}$ of size $\sigma:=|S|\le\sum_{i=1}^r 2^{2d_i+1}$, and $f(x)=\sum_{\gamma\in S}\hat{\tilde f}(\gamma)(-1)^{q_*(x)\oplus\gamma\cdot x}$ is an orthonormal full-support stabilizer decomposition with $\sum_{\gamma\in S}|\hat{\tilde f}(\gamma)|^2=\delta(f)$, stabilizer extent $\xi(\hat f)\le\sigma$, coefficient mass $L(f)=L_\mu(f)\le\sqrt{\sigma\delta(f)}$, and for every $\epsilon\in(0,1/2)$,
$$\deg_\epsilon(f)\le 3\bigl(48\sqrt{\sigma\delta(f)}/\epsilon+2\bigr).$$

## Description

Exploits symplectic-rank proximity of the quadratic forms $q_i$ in the computational basis. (1) Writing $(q_i\oplus q_*)|_{A_i}=\sum_{m=1}^{d_i}y_{i,2m-1}y_{i,2m}\oplus\beta_i$ in Dickson normal form and conditioning on the $d_i$ isotropic coordinates $(y_{i,1},y_{i,3},\dots,y_{i,2d_i-1})=u\in\mathbb F_2^{d_i}$ partitions $A_i$ into $2^{d_i}$ subflats on which $q_i\oplus q_*$ reduces to the linear form $\sum_{m=1}^{d_i}u_my_{i,2m}\oplus\beta_i$. Because this is a disjoint support partition, the coefficients $c_i$ and their $2$-adic valuations are completely unchanged. (2) For full-support states, twisting by $(-1)^{q_*(x)}$ reduces each term $s_i$ to a function of $2d_i+1$ linear forms with Fourier sparsity $\le 2^{2d_i+1}$, so $\tilde f=(-1)^{q_*}f$ has Fourier sparsity $\sigma\le\sum_{i=1}^r 2^{2d_i+1}$. By Parseval's identity in the orthonormal character basis, all cancellation among $c_1,\dots,c_r$ collapses into orthonormal coefficients $\hat{\tilde f}(\gamma)$ with $\ell_2^2$-sum $\delta(f)$ and $\ell_1$-sum $\le\sqrt{\sigma\delta(f)}$, yielding an orthonormal full-support stabilizer decomposition of $f$ to which the full-support clause of [[S1483]] applies directly.

## Evidence

`attacks/round31-argon/12-approx-degree-feature-clustering.md` Section 4, Theorem 4.1.

## History

- 2026-10-22 created in round 31 by agent 12.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R04.md`): Minor. Clauses 1, 2 verified. Route omits the one line for $\xi$; card's "$L(f)=L_\mu(f)$" is true only as the mass of this decomposition ($\kappa_i=0$), false for infima. |
