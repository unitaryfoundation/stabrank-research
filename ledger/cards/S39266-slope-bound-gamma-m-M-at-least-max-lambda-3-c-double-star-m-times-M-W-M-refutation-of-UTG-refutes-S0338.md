---
id: S39266
aliases: [S39266]
kind: theorem
title: gamma(m,M) >= max(lambda(3), c** m) M for all m >= 3, M; a single-block refutation of UTG forces lambda(3) <= (1+delta)/2 and c** = 0, refuting S0338
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0301, S0350]
assumes: []
concludes: []
related: [S39261, S39265, S0338, S0339]
proofs: [attacks/round59-bk-star/18-uniformity-in-Psi.md]
referees: [attacks/round59-bk-star/20-referee-18.md]
superseded_by:
tags: [W-product, gamma, slope, uniformity]
lean:
statement_sha: 17dd93cf64cd30ba
---

## Statement

Let $\lambda(a)=\lim_b\gamma(a,b)/b$ and $c^{**}=\inf_a\lambda(a)/a$ ([[S0350]]). Then for all integers $m\ge3$ and $M\ge1$,
$$\gamma(m,M)\ \ge\ \max\{\lambda(3),\ c^{**}m\}\,M .$$
Consequently, fix $\delta>0$. If for infinitely many $m$ there is $M_m\ge m$ with $\gamma(m,M_m)<(1+\delta)\lceil M_m/2\rceil$, then $\lambda(3)\le\frac{1+\delta}2$ and $c^{**}=0$.

## Description

Proof.
- Subadditivity: $W_{b+b'}=W_b\otimes|0^{b'}\rangle+|0^b\rangle\otimes W_{b'}$, so $\gamma(a,b+b')\le\gamma(a,b)+\gamma(a,b')$. By Fekete's lemma, $\lambda(a)=\inf_b\gamma(a,b)/b$.
- Monotonicity in $a$: $\langle0|^{\otimes(m-3)}$ maps $W_m$ to $W_3$, so $\lambda(m)\ge\lambda(3)$. By definition $\lambda(m)\ge c^{**}m$.
- For the consequence: $\lambda(3)\le\lambda(m)\le\gamma(m,M_m)/M_m<(1+\delta)\frac{m+1}{2m}$, and $c^{**}\le\lambda(m)/m<\frac{1+\delta}m$. Let $m\to\infty$.

Readings for UTG ([[S39261]]) at single-block bases $W_M$:
- If $\lambda(3)>\frac12$, UTG holds at every large $W_M$, uncapped, for any $\delta<2\lambda(3)-1$.
- If [[S0338]] holds ($c^{**}>0$), UTG holds at every $W_M$ once $m\ge2(1+\delta)/c^{**}$.
- A refutation along $W_M$ bases refutes the milestone S0338. It also needs a construction with slope near $\frac12$ at block size $m\to\infty$. Known constructions have $\lambda(3^j)\le\frac{3^j}4+O(1)$ (S0350), and $\frac12\le\lambda(3)\le\frac56$.
- [[S39265]] proves the single-block case unconditionally up to $\lceil M/2\rceil\le m^{2-o(1)}$.

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.5 (Theorem 5).

## History

- 2026-11-23 created in round 59 by line 18 (uniformity in Psi).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/20-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
