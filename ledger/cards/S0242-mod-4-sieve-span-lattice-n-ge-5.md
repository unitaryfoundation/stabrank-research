---
id: S0242
aliases: [S0242]
kind: proposition
title: mod-4 sieve span for n >= 5 (corrected range of S0109): twelve rays, L_V/L_S = (R/varpi^2)^2, exchange depth of every residue class exactly 2; at n = 4 class 0 is a line
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101]
related: [S0109, S0054, S0108, S4181]
proofs: [attacks/round25-exchange/01-basis-exchange.md, attacks/round25-exchange/08-referee-01.md]
referees: [attacks/round37-referee/referee-R23.md]
superseded_by:
tags: [exact, 2-adic, exchange, sieve]
statement_sha: 96088d58ea94f582
---

## Statement

Let $V=\mathrm{span}\{i^{j|x|}:j\in\mathbb Z_4\}$ (functions of $|x|\bmod4$, values $(f_0,f_1,f_2,f_3)$ by residue). For $n\ge5$: $\Sigma(V)$ consists of the eight full-support states $i^{a\lambda}(-1)^{be_2}$ ($\lambda=|x|\bmod2$, $e_2=\sum_{i<j}x_ix_j$, $a\in\mathbb Z_4$, $b\in\mathbb F_2$), the parity indicators $\mathbf 1_{\mathrm{even}},\mathbf 1_{\mathrm{odd}}$ and $(-1)^{e_2}\mathbf 1_{\mathrm{even}},(-1)^{e_2}\mathbf 1_{\mathrm{odd}}$; $L_V=R^4$, $L_S(V)=\{f:f_0\equiv f_2,\ f_1\equiv f_3\ (\bmod2)\}$, $L_V/L_S\cong(R/\varpi^2)^2$, $a_{\max}(V)=2$, and $e^{\min}(V,\mathbf 1_{\{|x|\equiv c(4)\}})=2$ for every residue $c$, realised by $\mathbf 1_{\{|x|\equiv1(4)\}}=\frac12(\mathbf 1_{\mathrm{odd}}+(-1)^{e_2}\mathbf 1_{\mathrm{odd}})$ (presented depth $4$). For $n=4$: the class $\{|x|\equiv0(4)\}=\{0,1^4\}$ is an affine line, $\Sigma(V)$ has the thirteenth ray $\mathbf 1_{\{0,1^4\}}$, $L_S(V)=R(1,0,0,0)\oplus R(0,0,1,0)\oplus\{(0,f_1,0,f_3):f_1\equiv f_3\ (\bmod2)\}$, $L_V/L_S\cong R/\varpi^2$, $a_{\max}=2$, and $e^{\min}(V,\mathbf 1_{\{|x|\equiv c(4)\}})$ is $2$ for $c\in\{1,3\}$ and $0$ for $c\in\{0,2\}$.

## Description

Replacement for [[S0109]], which stated the $n\ge5$ facts for $n\ge4$. The flatness of single residue classes fails for classes $1,2,3$ as soon as $n\ge4$ but for class $0$ only from $n\ge5$ ($0,e_{1234},e_{1235}$ sum to $e_{45}$); at $n=4$ class $0$ is the line $\{0000,1111\}$. Everything else (the eight symmetric Clifford phases, the four parity-class rays, the lattice) is as in route 01 Prop 4.5, re-derived in `08-referee-01.md` §8. The rigid rank-2 span $\mathrm{span}(\mathbf 1_{\mathrm{odd}},(-1)^{e_2}\mathbf 1_{\mathrm{odd}})$ of $\mathbf 1_{\{|x|\equiv1(4)\}}$ (route 01 Cor 5.2, [[S0110]]) is fine for all $n\ge4$.

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 4.5, Cor 5.2; `attacks/round25-exchange/08-referee-01.md` §8.

## History

- 2026-10-02 created in round 25 by referee agent 08, superseding S0109.
- 2026-10-30 Edge S0110 dropped: the lattice computation of route 01 Prop 4.5 does not invoke it, and it appears only in a remark; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R23.md`): Minor. Every clause rechecked at $n\ge5$ and $n=4$. Route and referee test only single classes and parity classes for flatness; residue sets of size 2 and 3 need excluding too, done in the notes. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
