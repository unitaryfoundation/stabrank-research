---
id: S40802
aliases: [S40802]
kind: proposition
title: calibration of BJ (corrects S40688) - optimal W_m terms have dim <= m^(1/2+o(1)), O(m log m) W_m has 4/5 high-junk terms, and S0319 has 1/9 terms with Delta=2 > 0 (violating S40410 for large j) but avg support < 4 (NORM-BASED in (a))
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S0319, S34343, S35821, S36060, S36660, S36780, S37384]
assumes: []
concludes: []
related: [S0339, S35863, S40408, S40410, S40688, S40800, S40803]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md, attacks/round62-dicke-beyond-32-25/11-referee-08.md]
referees: []
superseded_by:
tags: [W-state, second-layer, junk-excess, calibration, construction, NORM-BASED, round62]
lean:
statement_sha: cf481d37385926b2
---

## Statement

For a stabilizer state $w$ with support $A_w=a_w+V_w$ ([[S36780]]) and a coordinate block $A$, let $I_w^A:=\{i\in A:e_i\in\pi_A(A_w)\}$, $\pi_w^A:=\dim\pi_A(V_w)$, $\Delta_w^A:=\pi_w^A-\max(|I_w^A|-1,0)$, and $C(\pi_A(V_w)):=\{i\in A:\exists v\in\pi_A(V_w),\,v_i=1\}$ (omitting the superscript $A$ when $A$ is the full qubit set).
- (a) *(Layer-1 calibration.)*
  1. (NORM-BASED.) In every optimal decomposition $T$ of $W_m$ ($m\ge 4$, $|T|=\lceil m/2\rceil$), every term $w\in T$ satisfies $\dim V_w<4(\lfloor\Lambda(\lceil m/2\rceil)\rfloor+1)+2=m^{1/2}2^{O(\sqrt{\log m})}$.
  2. (Pure algebra.) For every $m=2^r\ge 16$, there exists a zero-sum-free decomposition $T$ of $W_m$ of size $K\le 12 m\log_2 m$ in which strictly more than $\frac45 K$ terms satisfy $I_w=\emptyset$ and $\Delta_w=\dim V_w\ge m-3-\lceil\log_2(5 m\log_2 m)\rceil=m-O(\log m)$.
- (b) *(Layer-2 calibration of [[S40410]] against [[S0319]]; pure algebra.)* In the recursive block decomposition of $W_{3^j}\otimes W_{3^j}$ ([[S0319]], $K_j=\frac{9^j+3}{4}$ terms):
  1. for every $j\ge 2$, exactly $\frac{9^j-9}{36}=\frac19 K_j-\frac13$ terms have $I_w^A=\emptyset$ and block-$A$ junk excess $\Delta_w^A=2>0=\max\big(\frac{3^j\lceil 3^j/2\rceil}{16 K_j}-1,0\big)$; consequently, for every $\delta\in(0,1]$ there exists $j_0(\delta)$ such that this decomposition violates the inequality of [[S40410]] for all $j\ge j_0(\delta)$ (and for every $m=12r$, $r\ge 1$, decomposing depth-$1$ junk via $W_4=\frac12(u_4+v_4)$ gives a decomposition of $W_m\otimes W_m$ of size $K=m^2/4$ in which $\frac19 K$ terms have $I_w^A=\emptyset$ and $\Delta_w^A=3$);
  2. yet for every $j\ge 1$, the average block-$A$ coordinate support size of [[S0319]] satisfies $\frac{1}{K_j}\sum_{w}|C(\pi_A(V_w))|=\frac{4(9^j-3^j)}{9^j+3}<4$.

## Description

Corrected replacement for [[S40688]]. Fixes a quantifier-order bug in [[S40688]](b.1), which wrote "for every $j\ge 2$: ... violating the inequality of [[S40410]] for every $\delta\in(0,1]$" — false at fixed $j$ for small $\delta$ (e.g., at $j=2$, $K_2=21$ and the count $2\le 21^{1-\delta}$ holds for all $\delta\le 1-\log_{21}2\approx 0.772$; even at $j=5$, $1640\le 14763^{1-\delta}$ holds for all $\delta\le 0.228$). The violation holds for every $\delta\in(0,1]$ once $j\ge j_0(\delta)$ (since $\frac19 K_j-\frac13=\Theta(K_j)\gg K_j^{1-\delta}$), genuinely refuting [[S40410]] Description's claim that all known $W$-product constructions have $\Delta_w^A=0$ and flagging a conflict with [[S40410]] if [[S0319]] is optimal and structurally unique. Also defines $I_w^A,\Delta_w^A,C(\cdot)$ inline and adds [[S34343]], [[S36780]] to `uses`.

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.3 (Proposition 1.9).
- `attacks/round62-dicke-beyond-32-25/11-referee-08.md`, Section 2.3.

## History

- 2026-11-25 created in round 62 by referee 11 as corrected replacement for S40688.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
