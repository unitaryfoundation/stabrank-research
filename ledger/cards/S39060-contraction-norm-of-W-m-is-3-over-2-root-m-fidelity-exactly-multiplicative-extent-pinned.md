---
id: S39060
aliases: [S39060]
kind: theorem
title: contraction norm of W_m is 3/(2 sqrt m); F(W_m x Psi) = (9/4m) F(Psi) exactly, extent pinned in [4m/9,(m+1)/2]; nu(T) = cos(pi/8)
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0032]
assumes: []
concludes: []
related: [S38331, S38332, S38500, S39061, S39063, S39064]
proofs: [attacks/round59-bk-star/12-large-m-scalars.md]
referees: [attacks/round59-bk-star/15-referee-12.md]
superseded_by:
tags: [W-state, fidelity, extent, NORM-BASED, tower, T-state]
lean:
statement_sha: 3176f22576283aed
---

## Statement

For a vector $v$ write $\|v\|_\xi=\min\{\sum_k|a_k|:v=\sum_ka_k\hat s_k\}$ over normalized stabilizer states $\hat s_k$, $\xi(v)=\|v\|_\xi^2/\|v\|^2$, and $F(v)=\max_{\hat s}|\langle\hat s|v\rangle|^2/\|v\|^2$. For a vector $\phi$ on a qubit set $C$ let
$$\nu(\phi)=\sup\big\{\|(\langle\hat\phi|_C\otimes I_R)\,\hat t\|_\xi\big\},$$
the supremum over finite qubit sets $R$ disjoint from $C$ and normalized stabilizer states $\hat t$ on $C\cup R$.

(i) For all nonzero $\phi$ on $C$ and $\Psi$ on $R$: $F(\phi)F(\Psi)\le F(\phi\otimes\Psi)\le\nu(\phi)^2F(\Psi)$, and $\xi(\Psi)/\nu(\phi)^2\le\xi(\phi\otimes\Psi)\le\xi(\phi)\xi(\Psi)$. Also $\nu(\phi\otimes\phi')\le\nu(\phi)\nu(\phi')$.

(ii) For $m\ge3$, $\nu(W_m)=\frac3{2\sqrt m}$. Hence for every $\Psi\ne0$:
$$F(W_m\otimes\Psi)=\tfrac9{4m}F(\Psi),\qquad\tfrac{4m}9\,\xi(\Psi)\le\xi(W_m\otimes\Psi)\le\tfrac{m+1}2\,\xi(\Psi),$$
so $F(W_m^{\otimes j})=(\frac9{4m})^j$ and $\xi(W_m^{\otimes j})\ge(\frac{4m}9)^j$.

(iii) $\nu(T)=\cos\frac\pi8$ for $T=|0\rangle+e^{i\pi/4}|1\rangle$. Hence $F(T\otimes\Psi)\le\cos^2\frac\pi8\,F(\Psi)$, $F(T^{\otimes k})=\cos^{2k}\frac\pi8$ and $\nu(T^{\otimes k})\le\cos^k\frac\pi8$.

## Description

NORM-BASED. The proof of (ii) uses only that the support of $W_m$ (the unit vectors) is affinely independent.
- A stabilizer state with $C$-support flat of dimension $d$ meets at most $d+1$ units.
- Its slices all have norm $2^{-d/2}$.
- So $\langle\hat W|_C\hat t$ is a sum of at most $d+1$ stabilizer vectors of norm $2^{-d/2}m^{-1/2}$.
- The maximum of $(d+1)2^{-d/2}$ is $\frac32$, at $d=2$.

The lower bound is $F(W_m)=\frac9{4m}$ (S0032), attained by the plane state on $\{e_a,e_b,e_c,e_a+e_b+e_c\}$.

The duality step for (i) is $\langle\hat s|\hat\phi\otimes\hat\Psi\rangle=\langle(\langle\hat\phi|_C\otimes I)\hat s\,|\,\hat\Psi\rangle$. The extent part applies $\langle\hat\phi|_C$ to an $\ell_1$-optimal decomposition.

For (iii), a non-product stabilizer state on $\{c\}\cup R$ has slices $\hat t_1=\mu P\hat t_0$. Then $\langle\hat T|_c\hat t=\frac12(I+\alpha P)\hat t_0'$ with $\alpha$ an odd eighth root of unity, and the atomic norm is at most $\frac{|1+\alpha|+|1-\alpha|}{2\sqrt2}=\cos\frac\pi8$.

Meaning: the W-input "fidelity $O(1/m)$" is exactly multiplicative over any base, and the extent is pinned to within $\frac98$ per block. Fidelity multiplicativity for $T^{\otimes k}$ is consistent with the literature (single-qubit products).

## Evidence

`attacks/round59-bk-star/12-large-m-scalars.md` §1.1 (Lemmas A, B, D, Corollary C).

## History

- 2026-11-23 created in round 59 (wave 2, line 12).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/15-referee-12.md (fixes listed there).
