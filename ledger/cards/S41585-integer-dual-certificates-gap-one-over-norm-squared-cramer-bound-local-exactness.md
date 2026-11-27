---
id: S41585
aliases: [S41585]
kind: proposition
title: integer dual certificates for zeta^|x| - a Gaussian-integer functional killing R stabilizer functions and not zeta^|x| forces sup error >= 1/norm^2; Cramer gives norm <= (R+1) R^(R/2), independent of m
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001]
related: [S0040, S3601, S41579, S41583]
proofs: [attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md]
referees: [attacks/round64-spectral-point/30-referee-error-reduction.md]
superseded_by:
tags: [T-state, approximate-rank, galois, liouville, dual-certificate, round64]
lean:
statement_sha: 407bfbdda151fbbf
---

## Statement

Let $\tau_m(x)=\zeta^{|x|}$ on $\mathbb F_2^m$, $\zeta=e^{i\pi/4}$, let $s_1,\dots,s_R$ be functions on $\mathbb F_2^m$ with values in $\{0,\pm1,\pm i\}$, and let $g=\sum_ic_is_i$ with $c_i\in\mathbb C$. (1) If $\lambda\in\mathbb Z[i]^{\mathbb F_2^m}$ satisfies $\sum_x\lambda_xs_i(x)=0$ for all $i$ and $\sum_x\lambda_x\tau_m(x)\ne0$, then $\max_{x\in\mathrm{supp}\lambda}|g(x)-\tau_m(x)|\ge\|\lambda\|_1^{-2}$. (2) If $\tau_m|_X\notin\mathrm{span}\{s_i|_X\}$ for a point set $X$, such a $\lambda$ exists with support in $X$, on at most $D+1$ points, and $\|\lambda\|_1\le(D+1)D^{D/2}$, where $D=\dim\mathrm{span}\{s_i|_X\}\le\min(R,|X|)$; hence $\max_{x\in X}|g(x)-\tau_m(x)|\ge(D+1)^{-2}D^{-D}$.

## Description

Proof. (1) $\sum_x\lambda_x\tau_m(x)=p+\zeta q$ with $p,q\in\mathbb Z[i]$ the sums over even and odd weights, $|p|+|q|\le\|\lambda\|_1$. Its relative norm $p^2-iq^2$ is a nonzero Gaussian integer, since $i$ is not a square in $\mathbb Q(i)$. So $|p+\zeta q|\ge1/|p-\zeta q|\ge1/\|\lambda\|_1$, while $|p+\zeta q|=|\sum_x\lambda_x(\tau_m-g)(x)|\le\|\lambda\|_1\max|g-\tau_m|$. (2) Choose an independent subfamily of size $D$ on $X$ and $D+1$ points where $[s_i(x_j)\,|\,\tau_m(x_j)]$ is nonsingular; let $\lambda$ be the cofactors of the last column. They are $D\times D$ minors of a matrix with entries of modulus at most 1, bounded by $D^{D/2}$.

Consequences. (a) Exact rank above $R$ forces sup error at least $(R+1)^{-2}R^{-R}$ for $R$ terms, uniformly in $m$; this improves the Gram form [[S41579]] when $m\gg\log R$. (b) Local exactness: an approximation with sup error below $2^{-Bm}$ is exact on every point set whose restricted span has $D\log_2D+2\log_2(D+1)<Bm$, in particular on every subcube of dimension about $\log_2(Bm)-\log_2\log_2(Bm)$. (c) In relation form: every integer relation $\sum_x\lambda_xv_x=0$ among the point vectors $v_x=(s_i(x))_i$ with $\|\lambda\|_1<\epsilon^{-1/2}$ must be balanced, $\sum_{|x|\equiv a}\lambda_x=\sum_{|x|\equiv a+4}\lambda_x$ modulo 8 for $a=0,\dots,3$.

Limit. The Cramer certificate costs $R\log R$ bits of precision for $R$ terms, which is sharp for general matrices with entries in $\{0,\pm1,\pm i\}$. [[S41583]] asks for certificates of norm $2^{O(m)}$ when $R<2^{c'm}$; whether the structure of stabilizer functions provides them is open.

## Evidence

`attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`, Section 4. The mechanism (integrality, size, Galois conjugation, Cramer–Hadamard) is that of round 48, `attacks/round48-ideas/36-galois-liouville.md`, used here for distances.

## History

- 2026-11-26 created.
- 2026-11-26 round 64 referee (`attacks/round64-spectral-point/30-referee-error-reduction.md`, claim C4): Correct. $p^2-iq^2\ne0$ because $i$ is not a square in $\mathbb Q(i)$; the bound $\|\lambda\|_1^{-2}$ and the Cramer-Hadamard bound are right. Note: the error is a sup norm for unnormalised functions; for unit vectors in $\ell_2$ the bound carries a factor $2^{-m/2}$.
