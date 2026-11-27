---
id: S41082
aliases: [S41082]
kind: theorem
title: single-cut W-tower breaks m^3 up to m^(28/9 - o(1)) by combining S40447 with multi-block average-Schmidt-rank shell-E_infinity S40923 (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0030, S40447, S40923]
assumes: []
concludes: []
related: [S38296, S38297, S40924, S41080]
proofs: [attacks/round62-dicke-beyond-32-25/18-referee-14.md]
referees: [attacks/round62-dicke-beyond-32-25/30-referee-27.md]
superseded_by:
tags: [W-state, W-tower, multi-block, average-schmidt-rank, lower-bound, polynomial, NORM-BASED, round62]
lean:
statement_sha: 391184d88cd1e361
---

## Statement

There exists an absolute constant $C>0$ such that for every integer $m\ge 16$ and every integer $J$ with $4\log_2 m+70\le J\le m/16$, every decomposition $T$ of $W_m^{\otimes 2J}$ into stabilizer states with average Schmidt rank $\bar S:=\frac{1}{|T|}\sum_{t\in T}\mathrm{SR}_{C|R}(t)\ge 1$ across the single half-cut $C\mid R=(C_1\cdots C_J)\mid(C_{J+1}\cdots C_{2J})$ (arbitrary entanglement inside $C$ and inside $R$) satisfies
$$|T|\ \ge\ \bar S^{-\frac{3J}{3J+2}}\,(Jm)^{\frac{14J+8}{9J+6}}\,2^{-C\sqrt{\log_2(2Jm)}}.$$
In particular, for every $\theta\in(0,1]$ there exists $m_0(\theta)$ such that taking $J=\lfloor m^\theta\rfloor$ when $\theta\in(0,1)$ and $J=\lfloor m/16\rfloor$ when $\theta=1$, for all $m\ge m_0(\theta)$ one has
$$|T|\ \ge\ \bar S^{-1}\,m^{\frac{14(1+\theta)}{9}}\,2^{-C\sqrt{\log_2(2Jm)}},$$
crossing $m^2$ for every $\theta>\frac27$, crossing $m^3$ for every $\theta>\frac{13}{14}$, and reaching $\bar S^{-1}m^{\frac{28}{9}-o(1)}$ ($>m^{3.11}$) at $J=\lfloor m/16\rfloor$ on a single bipartite cut.

## Description

Direct synergy between Wave 1's refereed multi-block tower bound [[S40447]](a) ($\chi(W_m^{\otimes J})\ge(Jm)^{4/3}2^{-C_0\sqrt{\log_2(2Jm)}}$ for $m\ge 3, J\ge 4\log_2 m+70$) and Wave 3's Multi-Block Robust Shell-$E_\infty$ Theorem [[S40923]](a), strictly strengthening [[S40924]](a.2) / [[S41080]](a.2) (which fed [[S38296]]'s $(Jm^2)^{2/3-o(1)}$ and reached $m^{8/3-o(1)}$, crossing $m^2$ at $\theta>\frac25$).

Proof: Since $g:=\chi(W_m^{\otimes J})\ge\chi(W_m)=\lceil m/2\rceil\ge m/2$ ([[S0030]]) and $m\ge 16J$, we have $g\ge\max(4,J^2 m^{-\frac{J}{J+1}})$. Plugging [[S40447]](a) into [[S40923]](a) yields $(Jm)$-exponent $\frac{2J}{3J+2}+\frac43\cdot\frac{2J+2}{3J+2}=\frac{14J+8}{9J+6}$, with $2^{-10}(\log_2(2Jm))^{-\frac{J}{3J+2}}2^{-\frac{2J+2}{3J+2}C_0\sqrt{\log_2(2Jm)}}\ge 2^{-(C_0+11)\sqrt{\log_2(2Jm)}}$. For the $\theta$-substitution ($J\ge\frac{1}{32}m^\theta$, $J\ge 4\log_2 m+70$), the deficit from $\frac{14(1+\theta)}{9}$ is $(1+\theta)\frac{4}{9(3J+2)}\le\frac{2}{27\log_2 m}$, so $m^{\frac{4(1+\theta)}{9(3J+2)}}\le 2^{2/27}$ and $32^{14/9}<2^8$; taking $C:=C_0+19$ absorbs all factors into the same absolute constant $C$. NORM-BASED via [[S40447]] and [[S40923]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/18-referee-14.md`, Section 2.8.

## History

- 2026-11-25 created in round 62 by referee 18 (combining refereed S40447 and S40923).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
