---
id: S2304
aliases: [S2304]
kind: theorem
title: unconditional Omega(n^2 / log n) exact and approximate stabilizer rank lower bounds for MOD_3 and its Fourier transform
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0040, S1340, S1701, S1702, S2301, S2305]
assumes: []
concludes: []
related: [S1420, S1700, S1703, S1704, S1710, S0023]
proofs: [attacks/round31-argon/01-sinha-lovitz-mod3-lit.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by:
tags: [MOD3, lower-bound, approximate-rank, extent, Sinha-Lovitz, round31]
lean:
statement_sha: 0cd489777cfea33e
---

## Statement

Let $t^{(n)}_{3,j}=\mathbf 1_{S_j}$ with $S_j=\{x\in\mathbb F_2^n:|x|\equiv j\pmod 3\}$, density $\delta_j=|S_j|2^{-n}\ge\frac{1-2^{1-n}}{3}$, normalised state $\hat t^{(n)}_{3,j}=|S_j|^{-1/2}t^{(n)}_{3,j}$, and Fourier transform $\tilde t^{(n)}_{3,j}=H^{\otimes n}\hat t^{(n)}_{3,j}$. (1) Unconditionally, for all $n\ge2$ and $j\in\{0,1,2\}$, the exact stabilizer rank $k=\chi(t^{(n)}_{3,j})=\chi(\hat t^{(n)}_{3,j})=\chi(\tilde t^{(n)}_{3,j})$ satisfies
$$12\sqrt{k\log_2(2k)}\ \ge\ n\log_2(8-4\sqrt3)-\log_2\frac{3}{1-2^{1-n}}, \qquad \chi(t^{(n)}_{3,j})\ =\ \Omega\left(\frac{n^2}{\log n}\right).$$
(2) For the approximate stabilizer rank $\chi_\delta(\hat t^{(n)}_{3,j})=\chi_\delta(\tilde t^{(n)}_{3,j})$, we have $\chi_\delta(\hat t^{(n)}_{3,j})=1$ whenever $\delta\ge\sqrt{1-\delta_j}$ (attained by $\sqrt{\delta_j}|+\rangle^{\otimes n}$), whereas for every $0\le\delta<\sqrt{1-\delta_j}$ (in particular every fixed $0\le\delta<\sqrt{2/3}$ for $n$ large), $k=\chi_\delta(\hat t^{(n)}_{3,j})$ satisfies
$$12\sqrt{(k+1)\log_2(2k+2)}\ \ge\ n\log_2(8-4\sqrt3)+\log_2\frac{9\delta_j(1-\delta_j-\delta^2)}{4}, \qquad \chi_\delta(\hat t^{(n)}_{3,j})\ =\ \Omega_\delta\left(\frac{n^2}{\log n}\right).$$

## Description

Upgrades the conditional lower bounds of [[S1704]] and [[S1710]] on the $\mathrm{MOD}_3$ targets $t^{(n)}_{3,j}$ and their Fourier transforms $\tilde t^{(n)}_{3,j}=H^{\otimes n}\hat t^{(n)}_{3,j}$ to unconditional $\Omega(n^2/\log n)$ bounds, both exact and $\ell_2$-approximate up to the sharp approximation threshold $\delta=\sqrt{1-\delta_j}\to\sqrt{2/3}$. (1) Combine the unconditional extent lower bound $\xi(\hat t^{(n)}_{3,j})\ge\delta_j(8-4\sqrt3)^n$ of [[S1702]] (proved from $F_S(\hat\psi_3^{\otimes n})=((2+\sqrt3)/4)^n=(8-4\sqrt3)^{-n}$ in [[S1701]] and $|\langle\hat\psi_3^{\otimes n},\hat t^{(n)}_{3,j}\rangle|^2=\delta_j$) with the subexponential rank-extent bound $\xi(\hat t^{(n)}_{3,j})\le 2^{12\sqrt{k\log_2(2k)}}$ of [[S2301]]. (2) For $\delta\ge\sqrt{1-\delta_j}$, $\|\hat t^{(n)}_{3,j}-\sqrt{\delta_j}|+\rangle^{\otimes n}\|^2=1-\delta_j\le\delta^2$ gives $\chi_\delta=1$. For $0\le\delta<\sqrt{1-\delta_j}$ and a $k$-stabilizer span $V$ with $\|(I-P_V)\hat t^{(n)}_{3,j}\|\le\delta$, adjoin $|+\rangle^{\otimes n}$ to form $V'=V+\mathrm{span}\{|+\rangle^{\otimes n}\}$ ($\dim\le k+1$) and write $|u_j\rangle:=\hat t^{(n)}_{3,j}-\frac{1}{3\sqrt{\delta_j}}|+\rangle^{\otimes n}=\frac{1}{3\sqrt{\delta_j}}(\bar\zeta^j\hat\psi_3^{\otimes n}+\zeta^j\bar{\hat\psi}_3^{\otimes n})$. Since $|+\rangle^{\otimes n}\in V'$, $\|(I-P_{V'})|u_j\rangle\|\le\delta$ while $\||u_j\rangle\|^2=1-\delta_j+\frac{(3\delta_j-1)^2}{9\delta_j}\ge 1-\delta_j$, so $\|P_{V'}|u_j\rangle\|\ge\sqrt{1-\delta_j-\delta^2}$. Applying the span-capture bound [[S2305]] (1) to $V'$ on both $\hat\psi_3^{\otimes n}$ and $\bar{\hat\psi}_3^{\otimes n}$ gives $\sqrt{1-\delta_j-\delta^2}\le\frac{2}{3\sqrt{\delta_j}}\sqrt{\mathcal S(k+1)}(8-4\sqrt3)^{-n/2}$.

## Evidence

Complete proof in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` Section 6 (Theorem 6.1).

## History

- 2026-10-22 created in round 31 by agent 01.
