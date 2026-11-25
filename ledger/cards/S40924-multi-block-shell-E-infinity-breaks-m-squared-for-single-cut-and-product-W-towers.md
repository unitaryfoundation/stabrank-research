---
id: S40924
aliases: [S40924]
kind: theorem
title: multi-block shell-E_infinity shatters m^2 for single-cut W-towers up to m^(8/3) and product W-towers up to m^(4-delta) (NORM-BASED in a and b)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S33862, S37385, S38296, S39561, S40681, S40682, S40923]
assumes: []
concludes: []
related: [S38018, S38297, S39784, S40680, S40684, S40922]
proofs: [attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md]
referees: []
superseded_by: S41080
tags: [W-state, W-tower, multi-block, product-class, average-schmidt-rank, lower-bound, polynomial, NORM-BASED, round62]
lean:
statement_sha: 4802ce8fc0bddd80
---

## Statement

Let $\chi_{\mathrm{prod}}(W_m^{\otimes H})$ denote the least number of fully-product stabilizer states $\alpha_1\otimes\cdots\otimes\alpha_H$ spanning $W_m^{\otimes H}$, and for a bipartite cut $C\mid R$ let $\bar S:=\frac{1}{|T|}\sum_{t\in T}\mathrm{SR}_{C|R}(t)$ denote the average Schmidt rank of a decomposition $T$ across $C\mid R$.
- (a) (Single bipartite cut beats $4/3$ and shatters $m^2$, NORM-BASED.) There exists an absolute constant $C>0$ such that:
  1. for every $m\ge 1$, every decomposition $T$ of $W_m^{\otimes 4}$ with average Schmidt rank $\bar S$ across $(AB)\mid(CD)$ (arbitrary entanglement inside $AB$ and inside $CD$) satisfies $|T|\ge\bar S^{-3/4}\,m^{7/5}\,2^{-C\sqrt{\log_2(2m)}}$;
  2. for every $m\ge 16$ and every integer $J$ with $1+3\log_2 m\le J\le m/16$, every decomposition $T$ of $W_m^{\otimes 2J}$ with average Schmidt rank $\bar S$ across the single half-cut $(C_1\cdots C_J)\mid(C_{J+1}\cdots C_{2J})$ satisfies
     $$|T|\ \ge\ \bar S^{-\frac{3J}{3J+2}}\,J^{\frac{10J+4}{9J+6}}\,m^{\frac{14J+8}{9J+6}}\,2^{-C\sqrt{\log_2(2Jm)}}.$$
     In particular, at $J=\lfloor m^\theta\rfloor$ ($\theta\in(0,1]$, or $J=\lfloor m/16\rfloor$ at $\theta=1$, for $m\ge m_0(\theta)$), $|T|\ge\bar S^{-1}m^{\frac{14+10\theta}{9}}2^{-C\sqrt{\log_2(2Jm)}}$, crossing $m^2$ for every $\theta>\frac25$ and reaching $m^{8/3-o(1)}$ at $J=\lfloor m/16\rfloor$.
- (b) (Fully-product and coarse-superblock-product $W$-towers shatter $m^2$ up to $m^{4-\delta}$, NORM-BASED.) For all integers $J\ge 1$, $m\ge 16J$, and $t\ge 1$, putting $\alpha_J:=\frac{2J+2}{3J+2}\in(\frac23,\frac45]$,
  $$\chi_{\mathrm{prod}}\big(W_m^{\otimes(tJ)}\big)\ \ge\ 2^{-50}\,\left(\frac{(Jm)^2}{\log_2(2Jm)}\right)^{1-\alpha_J^{t-1}}\,\chi_{\mathrm{prod}}\big(W_m^{\otimes J}\big)^{\alpha_J^{t-1}},$$
  and the same lower bound with $\chi(W_m^{\otimes J})$ in place of $\chi_{\mathrm{prod}}(W_m^{\otimes J})$ holds for decompositions that are only product across the $t$ super-blocks of size $J$ (with arbitrary entanglement inside each super-block). Consequently, for every $\theta\in(0,1]$ and $\delta>0$, setting $t:=\lceil 1+\frac{\ln(4\theta/\delta)}{\ln(10/7)}\rceil$ and $J=\lfloor m^\theta\rfloor$ (or $J=\lfloor m/16\rfloor$ at $\theta=1$), there exist $c(\theta,\delta)>0$ and $m_0(\theta,\delta)$ such that for all $m\ge m_0(\theta,\delta)$,
  $$\chi_{\mathrm{prod}}\big(W_m^{\otimes(tJ)}\big)\ \ge\ c(\theta,\delta)\,\frac{m^{2+2\theta-\delta}}{\log_2(2m)},$$
  achieving $\Omega_\delta(m^{4-\delta}/\log m)$ at height $H=O_\delta(m)$ (quadratic in total qubit count $N=Hm$).
- (c) (Conditional under `E-AND_A`, non-NORM-BASED.) If there exist $A>2$, $c_*>0$, and $d_0\ge 1$ such that $E_\infty(d)\ge c_* d^A$ for all $d\ge d_0$ ([[S39784]]), then there exist $c_1=c_1(A,c_*,d_0)\in(0,1]$ and $m_1=m_1(A,c_*,d_0)$ such that for all $J\ge 1$, $m\ge\max(16J,m_1)$, and $g\ge\max(4,\,J^A m^{-\frac{J}{J+1}})$,
  $$\chi^{(g)}\big(W_m^{\otimes J}\big)\ \ge\ c_1\,\big((Jm)^A\big)^{1-\beta_{A,J}}\,g^{\beta_{A,J}},\qquad \beta_{A,J}:=\frac{A(J+1)}{A(J+1)+J},$$
  yielding $\chi_{\mathrm{prod}}(W_m^{\otimes(tJ)})\ge\Omega_{A,\theta,\delta}(m^{A(1+\theta)-\delta})$ for $J=\lfloor m^\theta\rfloor$ (or $\lfloor m/16\rfloor$ at $\theta=1$) and $t=O_{A,\theta,\delta}(1)$, reaching $m^{2A-\delta}\gg(Hm)^2$ at $H=O_{A,\delta}(m)$.

## Description

Immediate consequences of Multi-Block Robust Shell-$E_\infty$ ([[S40923]]), shattering the $m^2$ ceiling of single-block [[S40681]](c):
- (a) Feeds the unconditional general bounds [[S37385]] ($J=2$) and [[S38296]] ($1+3\log_2 m\le J\le m/16$) into [[S40923]](a), breaking $m^{4/3}$ at $W_m^{\otimes 4}$ across a single $(AB)\mid(CD)$ cut ($m^{7/5-o(1)}$) and breaking $m^2$ across a single half-cut of $W_m^{\otimes 2J}$ already at $J=m^{0.41}$ (reaching $m^{8/3-o(1)}$ at $J=\lfloor m/16\rfloor$).
- (b) Self-boosting induction on $t$ super-blocks of size $J$ using [[S40923]](b) (with uniform constant $2^{-50}$ since $2^{-10}(2^{-50})^{\alpha_J}\ge 2^{-50}$ for all $\alpha_J\le\frac45$) and base [[S40681]](c) reaches $m^{2+2\theta-\delta}/\log m$ at height $O_\delta(m^\theta)$ (and $m^{4-\delta}/\log m$ at height $O_\delta(m)$), matching quadratic growth in the total qubit count $N=Hm$ up to a single log factor.
- (c) Non-NORM-BASED conditional extension under [[S39784]] (with the exact threshold $g\ge\max(4,J^A m^{-\frac{J}{J+1}})$ needed to dominate the codimension-$J$ Grassmann loss when $A>2$, satisfied automatically by [[S40682]](a)'s base $g_1=\chi_{\mathrm{prod}}(W_m^{\otimes J})\ge c'_A m^{A-1/4}$ for $J\in[J_0(A),m/16]$). NORM-BASED in (a) and (b) via [[S40923]], [[S37385]], [[S38296]], [[S40681]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.3 (Theorem 1.5).

## History

- 2026-11-25 created in round 62 by line 14 (wave 3).
