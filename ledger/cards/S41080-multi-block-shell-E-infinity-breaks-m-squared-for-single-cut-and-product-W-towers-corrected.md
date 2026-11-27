---
id: S41080
aliases: [S41080]
kind: theorem
title: multi-block shell-E_infinity shatters m^2 for single-cut W-towers up to m^(8/3) and product W-towers up to m^(4-delta) (corrects S40924; NORM-BASED in a and b)
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S33862, S37385, S38296, S39561, S40681, S40682, S40923]
assumes: []
concludes: []
related: [S38018, S38297, S39784, S40680, S40684, S40922, S40924, S41082]
proofs: [attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md, attacks/round62-dicke-beyond-32-25/18-referee-14.md]
referees: []
superseded_by:
tags: [W-state, W-tower, multi-block, product-class, average-schmidt-rank, lower-bound, polynomial, NORM-BASED, round62]
lean:
statement_sha: 0cca904df010c384
---

## Statement

Let $\chi_{\mathrm{prod}}(W_m^{\otimes H})$ denote the least number of fully-product stabilizer states $\alpha_1\otimes\cdots\otimes\alpha_H$ spanning $W_m^{\otimes H}$, and for a bipartite cut $C\mid R$ let $\bar S:=\frac{1}{|T|}\sum_{t\in T}\mathrm{SR}_{C|R}(t)$ denote the average Schmidt rank of a decomposition $T$ across $C\mid R$.
- (a) (Single bipartite cut beats $4/3$ and shatters $m^2$, NORM-BASED.) There exists an absolute constant $C>0$ such that:
  1. for every $m\ge 1$, every decomposition $T$ of $W_m^{\otimes 4}$ with average Schmidt rank $\bar S$ across $(AB)\mid(CD)$ (arbitrary entanglement inside $AB$ and inside $CD$) satisfies $|T|\ge\bar S^{-3/4}\,m^{7/5}\,2^{-C\sqrt{\log_2(2m)}}$;
  2. for every $m\ge 16$ and every integer $J$ with $1+3\log_2 m\le J\le m/16$, every decomposition $T$ of $W_m^{\otimes 2J}$ with average Schmidt rank $\bar S$ across the single half-cut $(C_1\cdots C_J)\mid(C_{J+1}\cdots C_{2J})$ satisfies
     $$|T|\ \ge\ \bar S^{-\frac{3J}{3J+2}}\,J^{\frac{10J+4}{9J+6}}\,m^{\frac{14J+8}{9J+6}}\,2^{-C\sqrt{\log_2(2Jm)}}.$$
     In particular, for every $\theta\in(0,1]$ there exists $m_0(\theta)$ such that taking $J=\lfloor m^\theta\rfloor$ when $\theta\in(0,1)$ and $J=\lfloor m/16\rfloor$ when $\theta=1$, for all $m\ge m_0(\theta)$ one has $|T|\ge\bar S^{-1}m^{\frac{14+10\theta}{9}}2^{-C\sqrt{\log_2(2Jm)}}$, crossing $m^2$ for every $\theta>\frac25$ and reaching $m^{8/3-o(1)}$ at $J=\lfloor m/16\rfloor$.
- (b) (Fully-product and coarse-superblock-product $W$-towers shatter $m^2$ up to $m^{4-\delta}$, NORM-BASED.) For all integers $J\ge 1$, $m\ge 16J$, and $t\ge 1$, putting $\alpha_J:=\frac{2J+2}{3J+2}\in(\frac23,\frac45]$,
  $$\chi_{\mathrm{prod}}\big(W_m^{\otimes(tJ)}\big)\ \ge\ 2^{-50}\,\left(\frac{(Jm)^2}{\log_2(2Jm)}\right)^{1-\alpha_J^{t-1}}\,\chi_{\mathrm{prod}}\big(W_m^{\otimes J}\big)^{\alpha_J^{t-1}},$$
  and the same lower bound with $\chi(W_m^{\otimes J})$ in place of $\chi_{\mathrm{prod}}(W_m^{\otimes J})$ holds for decompositions that are only product across the $t$ super-blocks of size $J$ (with arbitrary entanglement inside each super-block). Consequently, for every $\theta\in(0,1]$ and every $\delta>0$, setting $t:=\max\!\left(1,\,\left\lceil 1+\frac{\ln(4\theta/\delta)}{\ln(10/7)}\right\rceil\right)$, and taking $J=\lfloor m^\theta\rfloor$ when $\theta\in(0,1)$ and $J=\lfloor m/16\rfloor$ when $\theta=1$, there exist $c(\theta,\delta)>0$ and $m_0(\theta,\delta)$ such that for all $m\ge m_0(\theta,\delta)$,
  $$\chi_{\mathrm{prod}}\big(W_m^{\otimes(tJ)}\big)\ \ge\ c(\theta,\delta)\,\frac{m^{2+2\theta-\delta}}{\log_2(2m)},$$
  achieving $\Omega_\delta(m^{4-\delta}/\log m)$ at height $H=O_\delta(m)$ (quadratic in total qubit count $N=Hm$).
- (c) (Conditional under `E-AND_A`, non-NORM-BASED.) If there exist $A>2$, $c_*>0$, and $d_0\ge 1$ such that $E_\infty(d)\ge c_* d^A$ for all $d\ge d_0$ ([[S39784]]), then there exist $c_1=c_1(A,c_*,d_0)\in(0,1]$ and $m_1=m_1(A,c_*,d_0)$ such that for all $J\ge 1$, $m\ge\max(16J,m_1)$, and $g\ge\max(4,\,J^A m^{-\frac{J}{J+1}})$,
  $$\chi^{(g)}\big(W_m^{\otimes J}\big)\ \ge\ c_1\,\big((Jm)^A\big)^{1-\beta_{A,J}}\,g^{\beta_{A,J}},\qquad \beta_{A,J}:=\frac{A(J+1)}{A(J+1)+J},$$
  yielding $\chi_{\mathrm{prod}}(W_m^{\otimes(tJ)})\ge\Omega_{A,\theta,\delta}(m^{A(1+\theta)-\delta})$ for every $\theta\in(0,1]$ and $\delta>0$ with $J=\lfloor m^\theta\rfloor$ (for $\theta\in(0,1)$) or $J=\lfloor m/16\rfloor$ (for $\theta=1$) and $t=O_{A,\theta,\delta}(1)$, reaching $m^{2A-\delta}\gg(Hm)^2$ at $H=O_{A,\delta}(m)$.

## Description

Corrected replacement for [[S40924]]. All core mathematics of [[S40924]] stands; two Statement boundary bugs and two proof slips identified by Referee 18 are repaired:
1. **Large-$\delta$ bug in (b):** [[S40924]](b) set $t:=\lceil 1+\frac{\ln(4\theta/\delta)}{\ln(10/7)}\rceil$, which is $\le 0$ whenever $\delta>\frac{40}{7}\theta$ (making $W_m^{\otimes(tJ)}$ undefined). Replaced by $t:=\max(1,\lceil 1+\frac{\ln(4\theta/\delta)}{\ln(10/7)}\rceil)$; when $t=1$ (i.e. $\delta\ge 4\theta$), $2\theta\le\delta/2$ so the base bound [[S40681]](c) with $(4/5)^{J-1}\le\delta/2$ already gives exponent $2-(4/5)^{J-1}\ge 2+2\theta-\delta$.
2. **$\theta=1$ wording in (a.2), (b), (c):** Clarifies $J=\lfloor m^\theta\rfloor$ for $\theta\in(0,1)$ and $J=\lfloor m/16\rfloor$ for $\theta=1$ (since $\lfloor m^1\rfloor=m>m/16$).
3. **Proof repairs (`18-referee-14.md` §2.5):** (i) In (a.2), the exact exponent difference is $\frac{10J+4}{9J+6}\theta+\frac{14J+8}{9J+6}-\frac{14+10\theta}{9}=-\frac{4(1+2\theta)}{9(3J+2)}<0$ (not $+\frac{4(1-\theta)}{9(3J+2)}$); because $J\ge 1+3\log_2 m$, $m^{\frac{4(1+2\theta)}{9(3J+2)}}\le 2^{4/27}$ and the floor factor $(1/32)^{10/9}$ are both absolute constants absorbed by raising $C$ by $7$, so the same absolute constant $C$ holds in both inequalities. (ii) In (c), $w>d$ follows directly from $w-d=Jm-J-(D_0+\Delta)-1\ge\frac34 m-1>0$ (rather than from the lower bound on $w$ alone).

Note: feeding refereed [[S40447]] in place of [[S38296]] upgrades (a.2) further to $m^{28/9-o(1)}$ on a single half-cut ([[S41082]]). NORM-BASED in (a) and (b).

## Evidence

- `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`, Section 1.3 (Theorem 1.5).
- `attacks/round62-dicke-beyond-32-25/18-referee-14.md`, Section 2.5.

## History

- 2026-11-25 created in round 62 by referee 18 as corrected replacement for S40924.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
