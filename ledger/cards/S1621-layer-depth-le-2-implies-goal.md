---
id: S1621
aliases: [S1621]
kind: theorem
title: S0727 (layer exchange depth <= 2) implies the goal with exponent 3 - eps, S0624, S1125, and uniformly in k chi(T^m) = 2^(Omega(m / log m))
status: deprecated
priority: high
date: 2026-10-10
round: attacks/round30-structure
uses: [S0004, S0100, S0302, S0620, S0623, S1620]
assumes: [S0727]
concludes: [S0622, S0624, S1125, S0023]
related: [S0625, S0633, S0338, S1122, S1142, S1143, S1181]
proofs: [attacks/round30-structure/01-bounded-depth.md]
referees: [attacks/round30-structure/10-referee-01.md]
superseded_by: S4195
tags: [Dicke, exact, 2-adic, exchange, reduction, general-k, T-state]
statement_sha: 87b5f5db9ae425e9
---

## Statement

Suppose the first question of [[S0727]] has a positive answer: $e^{\min}(\mathbf 1_{\Lambda_k})\le2$ for all $n\ge k\ge1$. Then for all $n\ge k\ge2$
$$\chi(D^n_k)\ \ge\ \Big(\frac{n-k+1}{k\,(\log_2n+\frac72)}\Big)^k ;$$
in particular $\chi(D^n_3)\ge n^{3-\epsilon}$ for every $\epsilon>0$ and large $n$ ([[S0622]] at $k=3$), [[S0624]] holds at $k=3$, $\chi(D^n_2)\ge\lceil\binom n2/D_2(a_N+4)\rceil=\Theta(n^2/\log^2n)$ ([[S1125]]), and
$$\chi(T^{\otimes m})\ \ge\ 3^{\,m/(16(\log_2m+7/2))-2}\quad(m\ge1),$$
so [[S0023]] holds, with $\chi(T^{\otimes m})=2^{\Omega(m/\log m)}$. The same conclusions with $\frac72$ replaced by $\frac{e+5}2$ follow if $e^{\min}(\mathbf 1_{\Lambda_k})\le e$ for one constant $e$ and all $n\ge k\ge2$; at a single fixed layer $k\ge3$ such a bound gives $\chi(D^n_k)\ge n^{k-\epsilon}$ and the goal with exponent $k-\epsilon$.

## Description

The fact named in the round-30 brief: bounded exchange depth of the layer is the strongest form of the conjecture. Proof: [[S1620]] at $e=2$; at $k=3$, $(n/(3\log_2n+c))^3\ge n^{3-\epsilon}$ eventually; [[S0624]] because $2\le n^{1/3-\delta}$ for $\delta<1/3$ and large $n$; at $k=2$, [[S1620]] with $T_2=a_N+4$. Goal: transfer [[S0302]] with $n=\lfloor m/4\rfloor+1$ as in [[S0623]]. Near-exponential clause: [[S1620]] is uniform in $k$; with $L=\log_2n+\frac72$ and $k=\lfloor n/(4L)\rfloor$ ($\ge2$ for $n\ge128$) one has $(n-k+1)/(kL)\ge4-1/L\ge3$, so $\chi(D^n_k)\ge3^{k}\ge3^{n/(4L)-1}$; then $n>m/4$ and $L\le\log_2m+\frac72$; for $m<508$ the right side is below $2\le\chi(T^{\otimes m})$.

Reading: the data behind S0727 ($n\le10$, [[S0726]]) say nothing about $k\approx n/\log n$, and $\chi(T^{\otimes m})\le2^{0.3963m}$ is consistent with the conclusion, so there is no contradiction; but S0727 as posed is far stronger than the goal (compare [[S0633]], where a log law gives $\Omega_k((m/\log m)^k)$ at each fixed $k$). The fixed-$k$ form is the fair conjecture. A refutation of S0727 is expected to come from $(7,2)$ ([[S1181]]: $\chi(D^7_2)=5$ iff the minimum over rank-attaining spans is $\ge3$) or from large $n$ ([[S1122]]: if $\chi(D^n_2)\le n$ at some $n\ge466$ the depth is $\ge3$).

## Evidence

`attacks/round30-structure/01-bounded-depth.md` Corollaries 1.3 and 1.4.

## History

- 2026-10-10 created in round 30 by route 01.
- 2026-10-10 refereed Correct by round 30 route 10 (`attacks/round30-structure/10-referee-01.md`): each conclusion re-derived (S0622 and S0624 at $k=3$, S1125 via $T_2=a_N+4$, S0023 via [[S0623]]); the uniform clause checked ($k=\lfloor n/(4L)\rfloor\ge2$ from $n\ge128$, ratio $\ge4-1/L\ge3$, transfer [[S0302]] with $n=\lfloor m/4\rfloor+1$, small $m<508$ below $2$); the fixed-$k$ form is in the Statement; assumes/concludes hygiene fine. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N40.md`): Overclaimed. "Same conclusions" keeps $D_2(a_N+4)$ for general $e$; the proof gives $D_2(a_N+e+2)$, so the exact $k=2$ bound is unproved for $e\ge3$. Every other clause is proved. |
- 2026-10-30 Referee N40, Overclaimed: the general-$e$ clause keeps $D_2(a_N+4)$. S4195 has $D_2(a_N+e+2)$, otherwise unchanged. attacks/round36-referee/Y3-report.md.
