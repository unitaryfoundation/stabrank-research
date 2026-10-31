---
id: S4195
aliases: [S4195]
kind: theorem
title: S0727 (layer exchange depth <= 2) implies the goal with exponent 3 - eps, S0624, S1125, and chi(T^m) = 2^(Omega(m / log m)), with the k = 2 threshold corrected for general e
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S0004, S0100, S0302, S0623, S1620]
assumes: [S0727]
concludes: [S0622, S0624, S1125, S0023]
related: [S1621, S0625, S0633, S0338, S1122, S1142, S1143, S1181]
proofs: [attacks/round30-structure/01-bounded-depth.md, attacks/round36-referee/referee-N40.md]
referees: [attacks/round37-referee/referee-R34.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, reduction, general-k, T-state, round36]
lean:
statement_sha: 7522a6b5b753d4f5
---

## Statement

Suppose the first question of [[S0727]] has a positive answer: $e^{\min}(\mathbf 1_{\Lambda_k})\le2$ for all $n\ge k\ge1$. Then for all $n\ge k\ge2$
$$\chi(D^n_k)\ \ge\ \Big(\frac{n-k+1}{k\,(\log_2n+\frac72)}\Big)^k ;$$
in particular $\chi(D^n_3)\ge n^{3-\epsilon}$ for every $\epsilon>0$ and large $n$ ([[S0622]] at $k=3$), [[S0624]] holds at $k=3$, $\chi(D^n_2)\ge\lceil\binom n2/D_2(a_N+4)\rceil=\Theta(n^2/\log^2n)$ ([[S1125]]), and
$$\chi(T^{\otimes m})\ \ge\ 3^{\,m/(16(\log_2m+7/2))-2}\quad(m\ge1),$$
so [[S0023]] holds, with $\chi(T^{\otimes m})=2^{\Omega(m/\log m)}$. The same conclusions with $\frac72$ replaced by $\frac{e+5}2$ and $D_2(a_N+4)$ replaced by $D_2(a_N+e+2)$ follow if $e^{\min}(\mathbf 1_{\Lambda_k})\le e$ for one constant $e$ and all $n\ge k\ge2$; at a single fixed layer $k\ge3$ such a bound gives $\chi(D^n_k)\ge n^{k-\epsilon}$ and the goal with exponent $k-\epsilon$.

## Description

Successor of [[S1621]], which referee N40 found Overclaimed in one token. "The same conclusions with $\frac72$ replaced by $\frac{e+5}2$" kept $D_2(a_N+4)$ for general $e$, but [[S1620]] at $k=2$ has $T_e=a_N-1+\lceil e+3\rceil=a_N+e+2$. So the exact $k=2$ bound was unproved for $e\ge3$, and $\Theta(n^2/\log^2n)$ was not at risk. For $e\le2$ the old form follows by monotonicity of $D_2$. Nothing else changes.

Proof as in S1621: [[S1620]] at $e=2$; at $k=3$, $(n/(3\log_2n+c))^3\ge n^{3-\epsilon}$ eventually; [[S0624]] because $2\le n^{1/3-\delta}$ for $\delta<1/3$ and large $n$; at $k=2$, [[S1620]] with $T_2=a_N+4$, or $T_e=a_N+e+2$ in general. Goal: transfer [[S0302]] with $n=\lfloor m/4\rfloor+1$ as in [[S0623]]. Near-exponential clause: with $L=\log_2n+\frac{e+5}2$ and $k=\lfloor n/(4L)\rfloor$ one has $(n-k+1)/(kL)\ge4-1/L\ge3$, so $\chi(D^n_k)\ge3^k\ge3^{n/(4L)-1}$; then $n>m/4$ and $L\le\log_2m+\frac{e+5}2$. If $k<2$ then $m/(16L_m)<2$ and the right side is below $1$, which settles all small $m$ for every $e$.

[[S0620]] is reached only through [[S1620]], so it is not in `uses`.

## Evidence

- `attacks/round30-structure/01-bounded-depth.md`, Corollaries 1.3, 1.4.
- `attacks/round36-referee/referee-N40.md`, S1621: every inequality rechecked.

## History

- 2026-10-30 created in round 36 by agent Y3 as the corrected form of S1621.
- 2026-10-30 Created by Y3 as the corrected form of S1621. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R34.md`): Correct. All consequences of S1620 at $e=2$ and general $e$ rechecked; $T_e=a_N+e+2$ at $k=2$; the $T$ bound holds for every $m\ge1$, including $k<2$; the fixed-layer clause holds. |
