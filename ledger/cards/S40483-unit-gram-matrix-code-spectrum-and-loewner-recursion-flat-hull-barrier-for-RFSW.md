---
id: S40483
aliases: [S40483]
kind: theorem
title: unit Gram matrix code spectrum, Loewner-order Pauli elimination recursion, and flat-hull barrier capping hull-code DP bounds for RFSW and RDS at m squared over log m
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S4394, S4460, S40161]
assumes: []
concludes: []
related: [S40160, S40162, S40220, S40221, S39984]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: []
superseded_by: S40560
tags: [barrier, leverage, gram, unit-gram, full-support, W-state, NORM-BASED, round62]
lean:
statement_sha: 5ad5f0787e1a0d04
---

## Statement

On $L^2(\mathbb F_2^m,\mathbb E)$, let $U=\mathrm{span}\{\hat e_1,\dots,\hat e_m\}$ with orthonormal basis $\hat e_i=2^{m/2}\delta_{e_i}$, $\hat w=m^{-1/2}\sum_{i=1}^m\hat e_i$, and for any subspace $V$ let $M(V):=P_UP_VP_U$ (so $M(V)_{ii}=2^{-m}K_V(e_i)$).
- (a) Let $\mathcal C$ be a stabilizer code of dimension $D=2^{m-h}$ ($0\le h\le m$) with abelian signed Pauli group $H$ having $H_Z=\{I\}$ and translation group $U_H\le\mathbb F_2^m$ ($\dim U_H=h$). Let $C_1,\dots,C_r$ be the equivalence classes on $[m]$ of $i\sim_H j\iff e_i+e_j\in U_H$. Then $\sum_{a=1}^r(|C_a|-1)\le h$; $M(\mathcal C)$ is block-diagonal across $C_1,\dots,C_r$ with rank-$1$ blocks, diagonal entries $M(\mathcal C)_{ii}=2^{-h}=D/2^m$, nonzero eigenvalues $|C_a|2^{-h}$, trace $mD/2^m$, Ky Fan $k$-norms $\|M(\mathcal C)\|_{(k)}\le\min(m,h+k)2^{-h}$ ($1\le k\le m$), and $\langle\hat w,M(\mathcal C)\hat w\rangle\le(1+\frac{h(h+1)}{m})2^{-h}$ for $0\le h\le m-1$ (tight at $h=1$ and $h=m-1$).
- (b) If $V=V_1+V_2$ with $V_1\subseteq\mathcal C$ (any stabilizer code with group $H$, $Q_g=\frac{I-g}{2}$), then in Loewner PSD order,
  $$M(V)\ \preceq\ M(\mathcal C)+2\,\mathbb E_{g\in H}M(Q_gV_2).$$
- (c) Consequently, running the [[S4394]](A) dynamic program through (b) yields $M(V)_{ii}\le2^{-m}\mathcal B_{\mathrm{DP}}(s)$ and $\mathrm{Tr}(M(V))\le m2^{-m}\mathcal B_{\mathrm{DP}}(s)$ (and $\|M(V)\|_{(k)}\le m2^{-m}\mathcal B_{\mathrm{DP}}(s)$), certifying from $M(V)_{ii}\ge1/m$ ($\forall i$) at most $\mathcal B_{\mathrm{DP}}(s)\ge2^m/m$, i.e. $v(m)=\Omega(m^2/\log m)$, with zero direct-sum gain over $q(m)$.

## Description

NORM-BASED spectral analysis and method barrier for the unit Gram matrix $M(V)=P_UP_VP_U$ associated with [[S40162]] (RDS) and [[S40221]] (RFSW). Although $M(V)$ escapes the scalar point-extremality barrier [[S40160]], Pauli block elimination lifts cleanly to Loewner matrix order on $M(V)$ (clause (b)), and every full-support cluster hull code $\mathcal C$ of dimension $D$ has completely flat leverage $K_{\mathcal C}(e_i)=D$ across all $m$ units simultaneously (clause (a)), with operator norm up to $(h+1)2^{-h}\approx mD/2^m$ at typical leaf depths $h\approx m-\sqrt s$. Hence any elimination bound that replaces phase clusters by their stabilizer code hulls is blind to the affine spread of the units and cannot prove RDS or RFSW without first breaking the $\sqrt s$ exponent of $\mathcal B_{\mathrm{DP}}$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.3 (Theorem 4).

## History

- 2026-11-25 created in round 62 by line 03.
