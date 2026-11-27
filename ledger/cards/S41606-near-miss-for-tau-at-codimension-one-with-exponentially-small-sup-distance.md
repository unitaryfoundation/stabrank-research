---
id: S41606
aliases: [S41606]
kind: proposition
title: near miss for tau_d at codimension one - 2^d - 1 stabilizer functions spanning a hyperplane that misses tau_d by sup distance at most 1/(3^(2^(d-3)+1) - 3), all of whose relations have l1-norm at least twice the inverse of that
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001]
related: [S41583, S41585, S41579, S41604, S41605, S41600, S0300]
proofs: [attacks/round64-spectral-point/10-short-relations.md]
referees: [attacks/round64-spectral-point/32-referee-lines-10-11.md]
superseded_by:
tags: [T-state, stabilizer-states, relation-lattice, near-miss, approximate-rank, barrier, round64]
lean:
statement_sha: 8340c37fe9805008
---

## Statement

Let $\zeta=e^{i\pi/4}$ and $\tau_d(x)=\zeta^{|x|}$ on $\mathbb F_2^d$; a *stabilizer function* is the unnormalised amplitude function of a stabilizer state ([[S0001]]); the pairing is $\langle\lambda,f\rangle=\sum_x\lambda_xf(x)$.

Let $d\ge3$ and $n=2^{d-2}$. There are $2^d-1$ stabilizer functions on $\mathbb F_2^d$ whose span $W$ is a hyperplane with $\tau_d\notin W$ and
$$0<\mathrm{dist}_\infty(\tau_d,W)\ \le\ \frac1{3^{n/2+1}-3}=\frac1{3^{2^{d-3}+1}-3},$$
and such that every nonzero $\lambda\in\mathbb Z[i]^{\mathbb F_2^d}$ with $\langle\lambda,s\rangle=0$ for all members $s$ of the family has $\|\lambda\|_1\ge2\,(3^{2^{d-3}+1}-3)$.

## Description

Construction. Label each coset of $\langle e_1,e_2\rangle$ as $\{a,b,c,d\}$ with $a,d$ of even and $b,c$ of odd weight, and split the $n$ cosets into two chains of $n/2$. On every flat take the growth gadget of [[S41605]] with units adapted to the weights ($u_a=u_b=1$, $u_c=-\zeta^{|b|-|c|}$, a sign $\eta$), link consecutive flats of a chain by $\epsilon_t\delta_{d_t}-\delta_{a_{t+1}}$, $\epsilon_t=-\zeta^{|d_t|-|a_{t+1}|}$, and join the tops of the two chains by one more link. The annihilator is a line $\mathbb C\lambda^0$ with Gaussian integer entries of moduli $3^{t-1}$ and $3^t$ along each chain, $\|\lambda^0\|_1=2(3^{n/2+1}-3)$. The pairing $\langle\lambda^0,\tau_d\rangle$ telescopes to $\lambda^0_{a_1}\zeta^{|a_1|}+\lambda^0_{a'_1}\zeta^{|a'_1|}$, a sum of two units of $\mathbb Z[i]$; flipping the sign $\eta$ of one top gadget flips one of the two terms, so one choice makes it nonzero (modulus $\sqrt2$ or 2). The distance is the equality case of the Holder bound, $|\langle\lambda^0,\tau_d\rangle|/\|\lambda^0\|_1$.

Instance $d=3$ (referee, written out): seven functions, $\|\lambda^0\|_1=12$, pairing $1-\eta_2$. For $\eta_2=+1$ the seven stabilizer functions span a hyperplane containing $\tau_3$; for $\eta_2=-1$, $\tau_3\notin W$ and $\mathrm{dist}_\infty(\tau_3,W)=\frac16$, the stated bound with equality.

What it says.

1. The Liouville-type bound of [[S41585]] ($\mathrm{dist}_\infty\ge(R+1)^{-2}R^{-R}$ for any family of $R$ terms missing $\tau$) is sharp for stabilizer families up to the factor $\log R$ in the exponent: here $R=2^d-1$ and the distance is at most $3^{-R/8}$. Certifying non-membership of $\tau$ in a span of $R$ stabilizer functions needs at least $0.19R$ bits of precision in the worst case.
2. Short unbalanced relations need not exist. Tensoring with all point masses on $m-d$ further coordinates gives $R=2^m-2^{m-d}$ stabilizer functions on $\mathbb F_2^m$ with $\tau_m\notin W$, every nonzero relation of norm at least $3^{2^{d-3}}$ and $\mathrm{dist}_\infty(\tau_m,W)\le3^{-2^{d-3}}$, which is below $2^{-Bm}$ for $d=\log_2(Bm)+4$. So a proof of the conjecture [[S41583]] must use the hypothesis $R<2^{c'm}$ beyond "the family does not span $\tau_m$".
3. Local exactness is sharp: a $2^{-Bm}$-approximant is exact on subcubes of dimension about $\log_2(Bm)-\log_2\log_2(Bm)$, and this can fail at dimension $\log_2(Bm)+4$.

Scope. $R=2^d-1$ is one less than the number of points. The proposition says nothing in the regime $R<2^{c'd}$, which is the regime of [[S41583]]; it does not refute it. The bound is in the sup norm against the unimodular $\tau_d$ (relative pointwise error); the normalised $\ell_2$ distance is not larger. Open (pointer): a near miss with $R\le2^{\theta d}$, $\theta<1$; the gadget spends about four functions per factor 3 and one function per point, and by [[S41600]] such a family cannot consist of low-phase-rank or locally generated functions.

## Evidence

`attacks/round64-spectral-point/10-short-relations.md`, Section 6 (Proposition 6.3 and the three consequences after it). Explicit $d=3$ table: `attacks/round64-spectral-point/32-referee-lines-10-11.md`, Section A5.2.

## History

- 2026-11-26 created from `attacks/round64-spectral-point/10-short-relations.md` (round 64, wave 2, proposed id kept). Referee `attacks/round64-spectral-point/32-referee-lines-10-11.md`, claim A5: Correct, verified in general (telescoping and the choice of sign) and by the explicit instance $d=3$, where the bound is attained. Novelty unchecked.
