---
id: S46982
aliases: [S46982]
kind: theorem
title: Lattice separation of a stabilizer span bounds its distance from T powers - dist(T^m, W) >= sep(W)^2 2^(-7m/2-2) with sep(W) the least distance from W to a Gaussian-integer vector outside W, and sep(W) >= (dim W + 1)^(-dim W/2)
status: deprecated
priority: normal
date: 2026-12-07
round: attacks/auto-S44741-certificate-height
uses: [S0001, S41585]
assumes: []
concludes: []
related: [S44741, S44740, S46980, S46981, S41583]
proofs: [attacks/auto-S44741-certificate-height/README.md#3-full-integer-certificates-are-governed-by-the-separation-of-w-from-mathbb-zin]
referees: [attacks/auto-S44741-certificate-height/referees.md#04-referee-s46982]
superseded_by: S46985
tags: [T-state, approximate-rank, integrality, error-ladder, lattice, NORM-BASED]
lean:
statement_sha: 44b2d335169e1588
---

## Statement

Let $N=2^m$, let $W\subseteq\mathbb C^N$ be the complex span of functions on $\mathbb F_2^m$ with values in $\{0,\pm1,\pm i\}$, $D=\dim W$, and
$$\mathrm{sep}(W)=\min\{\mathrm{dist}_2(z,W):z\in\mathbb Z[i]^N,\ z\notin W\}.$$
1. $\mathrm{sep}(W)>0$, and it equals the minimum $\lambda_1(L^*)$ of the dual of the relation lattice $L=\{\lambda\in\mathbb Z[i]^N:\sum_x\lambda_xw(x)=0\ \forall w\in W\}$, viewed as a lattice in $\mathbb R^{2N}$.
2. If $T^{\otimes m}\notin W$, then $\mathrm{dist}(T^{\otimes m},W)\ge\mathrm{sep}(W)^2\,2^{-7m/2-2}$.
3. $\mathrm{sep}(W)\ge(D+1)^{-D/2}$.
4. For $z\in\mathbb Z[i]^N\setminus W$ let $h(z)=\min\{\|\lambda\|_2:\lambda\in L,\ \sum_x\lambda_xz_x\ne0\}$. Then $h(z)\le2N/\mathrm{sep}(W)$ for every such $z$, and $h(z^*)\ge1/\mathrm{sep}(W)$ when $z^*$ attains $\mathrm{sep}(W)$.

## Description

Reading of the Statement. $W$ is the span of a given finite family $s_1,\dots,s_R$ of such functions (scaled stabilizer states), with $W\ne\mathbb C^N$ in item 1.

What it says. The integrality method of [[S41585]] needs an integer relation of $W$ that does not kill $\tau_m$; small relations are plentiful ([[S46981]](4)), and the difficulty is finding one outside the sublattice that kills $\tau_m$. By transference, the height of the worst such certificate is $1/\mathrm{sep}(W)$ up to a factor $2N$, and $\mathrm{sep}(W)$ depends on $W$ alone, not on $T$. Items 2 and 3 together give $\mathrm{dist}(T^{\otimes m},W)\ge(D+1)^{-D}2^{-7m/2-2}$, which is [[S44740]](1) up to a factor $2^{-3m}$; so the separation route contains the Cramer route. Any better lower bound on $\mathrm{sep}$ of stabilizer spans transfers at once to $T^{\otimes m}$ ([[S46983]], [[S46984]]).

Proof sketch. (1) The real orthogonal complement of the relation space $U$ is $\overline W$; $L$ is primitive in the unimodular $\mathbb Z^{2N}$, so $L^*=\pi_U(\mathbb Z^{2N})$, and $\|\pi_Uz\|=\mathrm{dist}(\bar z,W)$. (2) Banaszczyk's transference theorem ($\lambda_n(L)\lambda_1(L^*)\le n$, external) gives $n=\mathrm{rank}\,L$ independent relations of length at most $2N/\mathrm{sep}$; they cannot all kill $\tau_m$, because $\tau_m\notin W$; take one that does not, use $\|\lambda\|_1\le\sqrt N\|\lambda\|_2$ and [[S41585]](1), and multiply by $2^{-m/2}$. (3) Restrict to a circuit $X$ (as in [[S46980]](1)); there $\det(BB^*)\,\mathrm{dist}^2$ is a positive integer, and Hadamard bounds the Gram determinant by $(D_X+1)^{D_X}$. (4) Upper bound as in (2); lower bound by Cauchy-Schwarz on $\sum_x\lambda_x(z^*-w)_x$. NORM-BASED.

## Evidence

`attacks/auto-S44741-certificate-height/README.md#3-full-integer-certificates-are-governed-by-the-separation-of-w-from-mathbb-zin`; hand check at $m=1$ ($\mathrm{sep}=2^{-1/2}$, equality in item 3).

## History

- 2026-12-07 created by agent B (claim PR 205).
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`04-referee-S46982.md`): every step checked, including Banaszczyk transference and the $m=1$ case. Wording remarks: the Statement's "the complex span of functions with values in $\{0,\pm1,\pm i\}$" means the span of a given finite family, as in the proof; item 1 needs $W\ne\mathbb C^N$ (both now stated in the Description, since the Statement is sealed); the constant $2N$ can be sharpened to $2(N-D)$.
- 2026-12-07 deprecated, superseded by [[S46985]]: read literally, the sealed Statement takes $W$ to be all of $\mathbb C^N$ and omits $W\ne\mathbb C^N$, so the repair belongs in a new Statement, not in the Description (coordinator's check). The mathematics is unchanged.
