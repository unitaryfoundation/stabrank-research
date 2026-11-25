---
id: S40688
aliases: [S40688]
kind: proposition
title: calibration of BJ - optimal W_m terms have dim <= m^(1/2+o(1)), O(m log m) W_m has 4/5 high-junk terms, and S0319 has 1/9 terms with Delta=2 > 0 but avg support < 4 (NORM-BASED in (a))
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0319, S35821, S36060, S36660, S37384]
assumes: []
concludes: []
related: [S0339, S35863, S40408, S40410, S40685, S40690]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: []
superseded_by: S40802
tags: [W-state, second-layer, junk-excess, calibration, construction, NORM-BASED, round62]
lean:
statement_sha: 9c4aab00a82e8c1e
---

## Statement

- (a) *(Layer-1 calibration.)*
  1. (NORM-BASED.) In every optimal decomposition $T$ of $W_m$ ($m\ge 4$, $|T|=\lceil m/2\rceil$), every term $w\in T$ satisfies $\dim V_w<4(\lfloor\Lambda(\lceil m/2\rceil)\rfloor+1)+2=m^{1/2}2^{O(\sqrt{\log m})}$.
  2. (Pure algebra.) For every $m=2^r\ge 16$, there exists a zero-sum-free decomposition $T$ of $W_m$ of size $K\le 12 m\log_2 m$ in which strictly more than $\frac45 K$ terms satisfy $I_w=\emptyset$ and $\Delta_w=\dim V_w\ge m-3-\lceil\log_2(5 m\log_2 m)\rceil=m-O(\log m)$.
- (b) *(Layer-2 calibration of [[S40410]] against [[S0319]]; pure algebra.)* In the recursive block decomposition of $W_{3^j}\otimes W_{3^j}$ ([[S0319]], $K_j=\frac{9^j+3}{4}$ terms), for every $j\ge 2$:
  1. exactly $\frac{9^j-9}{36}=\frac19 K_j-\frac13$ terms have $I_w^A=\emptyset$ and block-$A$ junk excess $\Delta_w^A=2>0=\max\big(\frac{3^j\lceil 3^j/2\rceil}{16 K_j}-1,0\big)$, violating the inequality of [[S40410]] for every $\delta\in(0,1]$ (and for $m=12r$, decomposing depth-$1$ junk via $W_4=\frac12(u_4+v_4)$ gives $K=m^2/4$ with $\frac19 K$ terms having $I_w^A=\emptyset$ and $\Delta_w^A=3$);
  2. yet for every $j\ge 1$, the average block-$A$ coordinate support size of [[S0319]] satisfies $\frac{1}{K_j}\sum_{w}|C(\pi_A(V_w))|=\frac{4(9^j-3^j)}{9^j+3}<4$.

## Description

Calibrates Conjecture `BJ` ([[S40410]]) at layers 1 and 2. At layer 1, optimal decompositions cannot have terms of dimension $\ge m^{1/2+o(1)}$ (by [[S37384]] at $k=1$ + R5 [[S35821]] + [[S0030]], NORM-BASED), whereas zero-sum-free $O(m\log m)$ decompositions built by slicing a single top-level $(m-3)$-flat of the giant web [[S36060]] have $>80\%$ pure-junk terms with $\Delta_w=m-O(\log m)$. At layer 2, the sharpest known upper bound [[S0319]] ($K_j=(9^j+3)/4$, conjectured optimal by [[S0339]]) directly refutes the remark in [[S40410]] that all known constructions have $\Delta_w^A=0$, showing that [[S40410]]'s zero-floor threshold conflicts with [[S0319]] whenever [[S0319]] is optimal; meanwhile [[S0319]] has constant average coordinate support $<4$, motivating the calibrated conjecture `SC(eta)` ([[S40690]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.3 (Proposition 1.9).

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
