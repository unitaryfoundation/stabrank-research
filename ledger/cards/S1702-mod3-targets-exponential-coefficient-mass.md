---
id: S1702
aliases: [S1702]
kind: proposition
title: "every decomposition of the MOD_3 targets has coefficient mass L >= L_mu >= delta (sqrt 6 - sqrt 2)^n, exponential in n"
status: refereed
priority: high
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S1340, S1701]
assumes: []
concludes: []
related: [S1483, S1700, S1703, S1704, S1421, S2301, S2304, S2305]
proofs: [attacks/round30-structure/05-approx-degree-linear.md]
referees: [attacks/round30-structure/11-referee-05.md]
superseded_by: 
tags: [coefficients, extent, MOD3, obstruction, round30]
lean:
statement_sha: 454f6e3f1c223fa9
---

## Statement

Let $t^{(n)}_{3,j}=\mathbf 1_{S_j}$, $S_j=\{x\in\mathbb F_2^n:|x|\equiv j\ (3)\}$, $\delta_j=|S_j|2^{-n}\ge\frac{1-2^{1-n}}3$. If $t^{(n)}_{3,j}=\sum_ic_is_i$ with $c_i\in\mathbb C$ and $s_i$ unnormalised stabilizer states supported on flats $A_i$ (values in $\mu_4$ there), then
$$\sum_i|c_i|\ \ge\ \sum_i|c_i|\,2^{-\mathrm{codim}A_i/2}\ \ge\ \delta_j\,(\sqrt6-\sqrt2)^n\qquad(\sqrt6-\sqrt2=1.0352\ldots).$$
Equivalently the stabilizer extent of $t_{3,j}/\|t_{3,j}\|_2$ is at least $\delta_j(8-4\sqrt3)^n$.

## Description

Witness argument: $\langle\psi^{\otimes n},t_{3,j}\rangle=\bar\zeta^j|S_j|$ for $\psi=|0\rangle+\zeta|1\rangle$, while $|\langle\psi^{\otimes n},s_i\rangle|\le F^{n/2}2^{n/2}2^{(n-\mathrm{codim}A_i)/2}$ with $F=\frac{2+\sqrt3}4$ ([[S1701]]); $F^{-1/2}=\sqrt6-\sqrt2$. Unconditional and elementary: [[S1483]] with Smolensky's theorem gave only $L(t_{3,0})\ge c\sqrt n/\log n$. Consequence: the route to [[S1425]] through coefficient mass ([[S1483]], [[S1700]]: find a decomposition with $L\le C\chi^\gamma$, $\gamma<\frac14$) would prove $\chi(t_{3,0})\ge2^{\Omega(n)}$ and hence an exponential lower bound for $T^{\otimes m}$ ([[S1704]]): coefficient control is not a cheap route. The bound beats the trivial $L_\mu\ge\sqrt{\delta}$ from $n=16$ on and exceeds $1$ (so beats $L\ge1$) from $n=32$ on (exact $\delta_j$, `scripts/r30_11_check.py`; numbers also in `scripts/r30_05_fid.py`). The same witness gives exponential mass for every $0/1$ target with $|\sum_x\bar\zeta^{|x|}f(x)|\ge2^n(\sqrt6-\sqrt2)^{-(1-\eta)n}$.

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 1.2, Proposition 1.3; `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r30_05_fid.py 4`.

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 refereed Correct after fixes by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 4): witness $\langle\psi^{\otimes n},t_{3,j}\rangle=\bar\zeta^j|S_j|$, the triangle inequality with [[S1701]], $F^{-1/2}=\sqrt6-\sqrt2$ and the bound on $\delta_j$ re-derived. Description: old "beats the trivial $L_\mu\ge\sqrt{\delta}$ only for $n\ge27$ or so", new "from $n=16$ on, and exceeds $1$ from $n=32$ on". Statement unchanged. Status set to refereed.
