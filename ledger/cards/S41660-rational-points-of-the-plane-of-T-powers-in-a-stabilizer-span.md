---
id: S41660
aliases: [S41660]
kind: theorem
title: rational points of the plane span(T^m, (ZT)^m) - a stabilizer span meets the plane in 0, the plane, or a Q(i)-rational line, and a span containing a plane vector off the two cat axes has at least chi(T^m)/2 generators
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001]
related: [S3601, S41671, S41583, S41581, S0002]
proofs: [attacks/round64-spectral-point/13-adversary.md]
referees: [attacks/round64-spectral-point/31-referee-lines-12-13.md]
superseded_by:
tags: [T-state, galois, near-miss, approximate-rank, barrier, round64]
lean:
statement_sha: 8cdcb877563b48cd
---

## Statement

Let $\zeta=e^{i\pi/4}$ and, on $\mathbb F_2^m$, $\tau_m(x)=\zeta^{|x|}$ (so $T^{\otimes m}=2^{-m/2}\tau_m$),
$$\sigma_0(x)=i^{|x|/2}\,[\,|x|\text{ even}\,],\qquad\sigma_1(x)=i^{(|x|-1)/2}\,[\,|x|\text{ odd}\,],\qquad\phi_t=\sigma_0+t\,\sigma_1\ (t\in\mathbb C),\quad\phi_\infty=\sigma_1 .$$
Then $\tau_m=\phi_\zeta$, $Z^{\otimes m}\tau_m=\phi_{-\zeta}$, and $P_m=\mathrm{span}(\sigma_0,\sigma_1)=\mathrm{span}(T^{\otimes m},(ZT)^{\otimes m})$. Let $W$ be the span of $R$ stabilizer states on $m$ qubits.

1. $W\cap P_m$ is $0$, or $P_m$, or a line $\mathbb C\phi_t$ with $t\in\mathbb Q(i)\cup\{\infty\}$.
2. If $\phi_t\in W$ for some $t\notin\mathbb Q(i)\cup\{\infty\}$ (for instance $\tau_m\in W$), then $P_m\subseteq W$. Hence $\chi(\phi_t)=\chi(\tau_m)$ for every $t\notin\mathbb Q(i)\cup\{\infty\}$ and $\chi(\phi_t)\le\chi(\tau_m)$ for every $t$.
3. If $\phi_t\in W$ for some $t\notin\{0,\infty\}$, then $\chi(T^{\otimes m})\le2R$. Hence $\frac12\chi(T^{\otimes m})\le\chi(\phi_t)\le\chi(T^{\otimes m})$ for $t\in\mathbb Q(i)\setminus\{0\}$.
4. $\mathrm{dist}(T^{\otimes m},\mathbb C\phi_t)=\dfrac{|t-\zeta|}{\sqrt{2(1+|t|^2)}}$.

In particular, if $W$ contains a vector $a\,T^{\otimes m}+b\,(ZT)^{\otimes m}$ with $a\ne\pm b$, then $R\ge\frac12\chi(T^{\otimes m})$.

## Description

What it says. The only vectors of the plane other than multiples of $T^{\otimes m}$ and $(ZT)^{\otimes m}$ that can lie in a span of fewer than $\chi(T^{\otimes m})$ stabilizer states are $\mathbb Q(i)$-rational combinations of the two cat vectors $\sigma_0,\sigma_1$ (even and odd part of $\tau_m$), and such a near miss saves at most a factor 2 in rank. The last sentence is the case $t=\zeta\frac{a-b}{a+b}$.

Proof. (1) $W$ is spanned by vectors in $\mathbb Z[i]^{2^m}$, so $W=\ker M$ for a matrix $M$ over $\mathbb Q(i)$, and $W\cap P_m$ is the kernel of the two-column $\mathbb Q(i)$-matrix $[M\sigma_0\mid M\sigma_1]$: zero, everything, or a rational line. (2) An irrational line in that kernel forces the kernel to be $\mathbb C^2$; $\zeta\notin\mathbb Q(i)$. (3) $Z^{\otimes m}W$ is a span of $R$ stabilizer states containing $\phi_{-t}$, and $\phi_t,\phi_{-t}$ span $P_m$ for $t\ne0,\infty$, so $\tau_m\in W+Z^{\otimes m}W$. (4) In the orthonormal basis $\sigma_0/\|\sigma_0\|,\sigma_1/\|\sigma_1\|$, $T^{\otimes m}=(1,\zeta)/\sqrt2$ and $\phi_t\propto(1,t)$.

Item 2 is the Galois statement of [[S3601]] reproved in this form; items 1, 3, 4 are what answers the question of near misses through the plane. For fixed $m$ the set of rational $t$ with $\chi(\phi_t)<\chi(\tau_m)$ is finite.

Examples (pointer, verified by hand by the referee). $m=3$, $t=1$: $\phi_1=i^{\lfloor|x|/2\rfloor}=\frac{1+i}2\mathbf 1+\frac{1-i}2(-1)^{e_2(x)}$ has rank 2 while $\chi(T^{\otimes3})=3$; the span of $\mathbf 1$ and $(-1)^{e_2}$ captures $\frac{10+3\sqrt2}{16}\approx0.890$ of $T^{\otimes3}$ (distance $0.331$) and $\frac{10-3\sqrt2}{16}$ of $(ZT)^{\otimes3}$. $m=2$, $t=1+i$: distance $\frac{\sqrt2-1}{\sqrt6}\approx0.169$.

What it is for. It closes the adversary route "approximate $T^{\otimes m}$ by a vector of the plane": by item 3 the saving is at most a factor 2, so it cannot refute [[S41583]] or lower the rate of [[S41671]]. Rational points close to $\zeta$ exist (Pell convergents $t_k=(1+i)b_k/a_k$, distance about $(\sqrt2-1)^{2k}$), and combining two plane points on twice the qubits is a Newton step for $\sqrt i$ that squares the rank.

Limits. Says nothing about spans that miss the plane. Open: whether $\chi(\phi_t)<\chi(\tau_m)$ can hold for rational $t$ of large height.

## Evidence

`attacks/round64-spectral-point/13-adversary.md`, Section 2 (Proposition 2.1, Corollary 2.2, Examples 2.3 and 2.4, plane calculus).

## History

- 2026-11-26 created from `attacks/round64-spectral-point/13-adversary.md` (round 64, wave 2, proposed id kept; Proposition 2.1 and Corollary 2.2 in one card). Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, claim A2: Correct, both examples recomputed. Novelty unchecked.
