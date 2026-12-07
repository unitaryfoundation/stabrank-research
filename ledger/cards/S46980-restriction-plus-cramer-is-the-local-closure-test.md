---
id: S46980
aliases: [S46980]
kind: proposition
title: Restriction plus Cramer is exactly the local-closure test - at error 2^(-m^2) the Cramer-Hadamard bound on some point set certifies a span W iff tau_m lies outside the K_m-local closure of W, K_m ~ m^2/(2 log2 m); an approximation at that error forces every relation of W on at most K_m points to kill tau_m
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44741-certificate-height
uses: [S0001, S0040, S41585]
assumes: []
concludes: []
related: [S44741, S44740, S46981, S46982]
proofs: [attacks/auto-S44741-certificate-height/01-agent-height.md#1-local-closure-the-exact-strength-of-restriction-plus-cramer]
referees: [attacks/auto-S44741-certificate-height/02-referee-S46980.md]
superseded_by:
tags: [T-state, approximate-rank, integrality, error-ladder, NORM-BASED]
lean:
statement_sha: 16a8536bc538e5f3
---

## Statement

Let $\tau_m(x)=\zeta^{|x|}$ on $\mathbb F_2^m$ ($\zeta=e^{i\pi/4}$), so $T^{\otimes m}=2^{-m/2}\tau_m$. Let $W$ be the complex span of functions $s_1,\dots,s_R$ on $\mathbb F_2^m$ with values in $\{0,\pm1,\pm i\}$ (scaled stabilizer states), with $\tau_m\notin W$. For $X\subseteq\mathbb F_2^m$ write $W|_X$ for the restrictions and $D_X=\dim W|_X$. For $K\ge1$ let the $K$-local closure be $V_K(W)=\{f:f|_X\in W|_X$ for every $X$ with $|X|\le K\}$, and let $K_m=\max\{K\ge1:K^2(K-1)^{K-1}<2^{m^2-m/2}\}$ (so $K_m=(1+o(1))\,m^2/(2\log_2m)$).

1. If $z|_X\notin W|_X$ for some $z$ and $X$, then there is $X'\subseteq X$ with $z|_{X'}\notin W|_{X'}$ and $|X'|=D_{X'}+1$ (a circuit).
2. If $\tau_m\notin V_{K_m}(W)$, then $\mathrm{dist}(T^{\otimes m},W)>2^{-m^2}$, and the Cramer certificate of [[S41585]](2) on a set of at most $K_m$ points proves it.
3. If $\tau_m\in V_{K_m}(W)$, then for every point set $X$ with $\tau_m|_X\notin W|_X$ the distance bound that [[S41585]](2) gives on $X$, $2^{-m/2}(D_X+1)^{-2}D_X^{-D_X}$, is at most $2^{-m^2}$.
4. Consequently, if $\mathrm{dist}(T^{\otimes m},W)\le2^{-m^2}$, then $\sum_x\lambda_x\tau_m(x)=0$ for every $\lambda\in\mathbb C^{\mathbb F_2^m}$ with $\sum_x\lambda_xs_i(x)=0$ for all $i$ and $|\mathrm{supp}\,\lambda|\le K_m$.

## Description

What it says. Restricting to a subcube, an affine subspace or any point set and then applying Cramer's rule (the method of [[S44740]]) has an exact limit at error $2^{-m^2}$: the Cramer-Hadamard bound succeeds precisely when some relation of $W$ on at most $K_m\approx m^2/(2\log_2m)$ points fails to kill $\tau_m$. (Item 3 bounds the worst-case Cramer-Hadamard value; an actual certificate on a larger set may have a smaller norm.) The threshold uses the convention $0^0=1$. So proving [[S44741]] by this route means showing that every family of $m^{2+\epsilon}$ stabilizer functions has a short relation that is not balanced against $\tau_m$. [[S46981]] shows where that can and cannot fail.

Proof sketch. (1) Take $X'$ minimal; if its relation space had dimension at least 2, the coordinate functionals and the functional $\lambda\mapsto\langle\lambda,z\rangle$ would have the same kernel on a 2-plane, giving a nonzero relation that kills $z$ with a zero coordinate, against minimality. (2) $D_X\le|X|-1\le K_m-1$ and the threshold make the Cramer bound exceed $2^{-m^2+m/2}$ in sup norm; the $\ell_2$ distance of unit vectors is at least $2^{-m/2}$ times the sup error. (3) By (1) every witnessing set contains a circuit of size above $K_m$, so $D_X\ge K_m$. (4) is the contrapositive of (2). NORM-BASED (certificate norms).

## Evidence

`attacks/auto-S44741-certificate-height/01-agent-height.md#1-local-closure-the-exact-strength-of-restriction-plus-cramer`, with Lemma 0.2 in `#0-setup`.

## History

- 2026-12-07 created by agent B (claim PR 205).
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`02-referee-S46980.md`): all items re-derived, including monotonicity of $(D+1)^{-2}D^{-D}$; the convention $0^0=1$ is now noted in the Description; the title and Description now say that the "iff" concerns the Cramer-Hadamard bound, since an actual certificate can have a smaller norm.
