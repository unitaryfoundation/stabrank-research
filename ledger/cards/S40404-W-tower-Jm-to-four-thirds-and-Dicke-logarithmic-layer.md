---
id: S40404
aliases: [S40404]
kind: theorem
title: simultaneous J-block descent gives chi(W_m^(x)J) >= (Jm)^(4/3 - o(1)) for J >= 10 log2(2m) and chi(D^n_k) >= n^(4/3 - o(1)) for 10 log2(2n) <= k <= n/3, beating S38296 by J^(2/3) and bypassing S38471 (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0314, S35821, S36660, S37700, S3796, S38471, S40403]
assumes: []
concludes: []
related: [S2305, S37820, S38018, S38296, S38297, S40409]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: [attacks/round62-dicke-beyond-32-25/06-referee-01.md]
superseded_by:
tags: [W-state, Dicke, tower, lower-bound, multi-block, descent, NORM-BASED]
lean:
statement_sha: d8fad2742d8a66a4
---

## Statement

There exists an absolute constant $C>0$ such that:
(a) For all integers $m\ge3$ and $J\ge2$,
$$\chi\big(W_m^{\otimes J}\big)\ \ge\ \min\Big\{\Big(\frac54\Big)^{J/2},\ (J m)^{4/3}\,2^{-C\sqrt{\log_2(2 J m)}}\Big\}.$$
In particular, whenever $m\ge3$ and $J\ge10\log_2(2m)$,
$$\chi\big(W_m^{\otimes J}\big)\ \ge\ (J m)^{4/3}\,2^{-C\sqrt{\log_2(2 J m)}}.$$
(b) For all integers $n\ge3$ and $k$ with $10\log_2(2n)\le k\le n/3$,
$$\chi\big(D^n_k\big)\ \ge\ n^{4/3}\,2^{-C\sqrt{\log_2(2n)}}.$$
(c) For all integers $m\ge3$, $j\ge1$, and $\ell\ge10\log_2(2m)$, $\chi(W_m^{\otimes(j+\ell)})\ge2\chi(W_m^{\otimes j})$ whenever $\chi(W_m^{\otimes j})\le\frac12((j+\ell)m)^{4/3}2^{-C\sqrt{\log_2(2(j+\ell)m)}}$. In particular, for every $\kappa\in(0,\frac12)$ and large $m$, $\chi(W_m^{\otimes J})$ strictly exceeds the barrier profile $r^*_J$ of [[S38471]] at $J=\lceil m^\kappa\rceil$ and satisfies $\chi(W_m^{\otimes\lfloor\sqrt m\rfloor})\ge m^{2-o(1)}$.

## Description

Unconditional simultaneous $J$-block descent for $W$-towers and Dicke states, strictly beating [[S38296]] ($(Jm^2)^{2/3-o(1)}$) by a polynomial factor $J^{2/3}$ (and removing its upper cap $J\le m^3$), strictly beating Sinha–Lovitz fidelity [[S2305]] ($J^2(\log m)^2/\log J$) across the entire range $10\log_2(2m)\le J\ll m^2$ (by up to $m^{2/3}$ at $J=m$), achieving the exact $n^{4/3-o(1)}$ bound with an absolute constant for Dicke states at $k=\Theta(\log n)$ up to $n/3$ (whereas [[S37820]] only approached $4/3$ strictly from below at fixed $k$ and [[S38296]] lost $k^{2/3}$), shrinking the open window of TG$''$ ([[S38297]]) at $\ell=\lceil m^\theta\rceil$ ($\theta>0$) from $[m^{4/3+2\theta/3-o(1)},m^{2+\epsilon})$ to $[m^{4/3+4\theta/3-o(1)},m^{2+\epsilon})$ (reaching $m^{2-o(1)}$ as $\theta\to\frac12$), and refuting the single-block barrier profile [[S38471]].

Proof: maintain $J\ge\lceil J_0/2\rceil$ active blocks of sizes $a_r\in[a_{\min},m]$ ($a_{\min}=\max(3,\lceil m/2\rceil)$); when an R5 move drops $a_r$ below $a_{\min}$, contract block $r$ with $\langle e_1|_{B_r}$ and delete it. Counting weight-$(1,\dots,1)$ points inside an affine flat of dimension $d_u$ by block filtration and AM–GM gives $\prod a_r\le K(d_{\max}/J+1)^J$, so when $K_0\le(5/4)^{J_0/2}$ every stage has $d_{\max}-J\ge J_0 m/30$. Theorem CC$^{\pm}_J$ ([[S40403]]) certifies a single-block R5 move fixing $\gtrsim J_0 m/(H^*\ln(J_0 m))$ terms at each of $L\ge\frac{J_0}{2}\cdot\frac m4=\frac{J_0 m}{8}$ stages; telescoping yields $K_0^{3/2}2^{O(\sqrt{\log(J_0 m)})}\ge(J_0 m)^2$. Part (b) transfers via [[S0314]] and [[S3796]] with $m=\lfloor n/k\rfloor$. Achieves the exact $N^{4/3}$ total-qubit ceiling of [[S40409]], so does not reach [[S38018]]. NORM-BASED via [[S40403]] ([[S36820]], [[S2303]](2)).

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.4 (Theorem 1.5).

## History

- 2026-11-25 created in round 62 by line 01.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
