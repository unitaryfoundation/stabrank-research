---
id: S40680
aliases: [S40680]
kind: theorem
title: robust shell-E_infinity lower bound - chi^(g)(W_a) >= (1/32) a^(2/5) g^(4/5) / (log2(2a))^(1/5) for all a, g >= 1 (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S33862, S39561, S40484]
assumes: []
concludes: []
related: [S33375, S33596, S33863, S38724, S40681, S40682]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: [attacks/round62-dicke-beyond-32-25/11-referee-08.md]
superseded_by:
tags: [W-state, robust-rank, lower-bound, polynomial, product-class, NORM-BASED, round62]
lean:
statement_sha: a0fb0c97d9ccbfef
---

## Statement

For every pair of integers $a\ge 1$ and $g\ge 1$, the $g$-robust stabilizer rank $\chi^{(g)}(W_a)$ of [[S33862]] satisfies
$$\chi^{(g)}(W_a)\ \ge\ \frac{1}{32}\,\frac{a^{2/5}\,g^{4/5}}{(\log_2(2a))^{1/5}}.$$

## Description

First superlinear lower bound on the robust stabilizer rank $\chi^{(g)}(W_a)$ (previously only the trivial bound $\chi^{(g)}(W_a)\ge\lceil a/2\rceil+g-1$ of [[S33862]](c) was known), proved completely without R5 descents, Lemma Q, or $2^{-O(\sqrt{\log a})}$ losses.

Proof idea: after projecting an optimal $g$-robust multiset $M$ onto $O_A$, trivial bounds $K\ge\max(a/2,g)$ force any counterexample into $a>2^{28}$ and $32 a^{3/4}(\log_2(2a))^{1/4}<g<2^{-25}a^2$. Partition $[1,D_{\max}]$ ($D_{\max}=\lfloor ag/(4K)\rfloor-1$) into $L=\lceil 4K/g\rceil$ dimension shells of width $\Delta=\lfloor D_{\max}/L\rfloor\gtrsim ag^2/(26 K^2)$; by pigeonhole some shell $M_{r^*}=M_{\mathrm{mid}}$ has size $\le\lfloor g/4\rfloor$, and by weight-$1$ averaging some coordinate $u\in[a]$ lies in at most $\lfloor g/4\rfloor$ thin terms $X_u=\{t\in M:\dim P_t\le D_0,\,e_u\in P_t\}$. Deleting $X=X_u\cup M_{\mathrm{mid}}$ ($|X|\le g/2<g$) preserves $W_a\in\mathrm{span}(M\setminus X)$ by $g$-robustness. Restricting to a uniformly random $w$-flat $F=e_u+V_F\subseteq\Gamma_u$ ($w=a-2-D_0-\lceil\log_2(2K)\rceil$) avoids every remaining thin term and yields $\delta_{e_u}\in\mathrm{span}\{t|_F:t\in M_{\mathrm{fat}}\}$ where every surviving term has support dimension $\ge d=\Delta-\lceil\log_2(2K)\rceil$. Applying [[S39561]] and [[S40484]](b) ($E_\infty(d)\ge d^2/(32\log_2(2d))$) gives $K^5\ge a^2 g^4/(23328\log_2(2a))$, contradiction. NORM-BASED through [[S40484]](b) / [[S4394]](A).

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.1 (Theorem 1.1).

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
