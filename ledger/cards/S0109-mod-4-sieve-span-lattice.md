---
id: S0109
aliases: [S0109]
kind: proposition
title: mod-4 sieve span: twelve stabilizer rays, L_V/L_S = (R/varpi^2)^2, exchange depth of 1_{|x| = 1 mod 4} is exactly 2
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101, S0110]
related: [S0054, S0108]
proofs: [attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round25-exchange/08-referee-01.md]
superseded_by: S0242
tags: [exact, 2-adic, exchange, sieve]
statement_sha: 54c70f21e8fa5d5c
---

## Statement

For $n\ge4$ let $V=\mathrm{span}\{i^{j|x|}:j\in\mathbb Z_4\}$ (functions of $|x|\bmod4$). Then $\Sigma(V)$ consists of the eight full-support states $i^{a\lambda}(-1)^{be_2}$ ($\lambda=|x|\bmod2$, $e_2=\sum_{i<j}x_ix_j$, $a\in\mathbb Z_4$, $b\in\mathbb F_2$), the parity indicators $\mathbf 1_{\mathrm{even}},\mathbf 1_{\mathrm{odd}}$ and $(-1)^{e_2}\mathbf 1_{\mathrm{even}},(-1)^{e_2}\mathbf 1_{\mathrm{odd}}$; $L_V=R^4$ (values by residue), $L_S(V)=\{f:f_0\equiv f_2,\ f_1\equiv f_3\ (\bmod 2)\}$, $a_{\max}(V)=2$, and $e^{\min}(V,\mathbf 1_{\{|x|\equiv c\ (4)\}})=2$ for every residue $c$, realised by $\mathbf 1_{\{|x|\equiv1(4)\}}=\frac12(\mathbf 1_{\mathrm{odd}}+(-1)^{e_2}\mathbf 1_{\mathrm{odd}})$ (presented depth $4$).

## Description

The only natural shallow high pieces of route 10 (the sieve in the junk reformulation of [[S0054]]) are, after exchange, two rigid depth-$2$ pairs (flat with and without the quadratic phase $(-1)^{e_2}$); the rank-$2$ span of $\mathbf 1_{\{|x|\equiv1(4)\}}$ is rigid ([[S0110]]). Conjecture (route file Cor 5.2): $e^{\min}(\mathbf 1_{\{|x|\equiv1(4)\}})=2$ over all rank-$2$ spans.

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 4.5, Cor 5.2.

**Referee 08 (§8): correct for $n\ge5$, false at $n=4$.** At $n=4$ the residue class $\{|x|\equiv0\ (4)\}=\{0000,1111\}$ is an affine line, so $\mathbf 1_{\{0,1^4\}}$ is a thirteenth stabilizer ray of $V$; then $L_S(V)=R(1,0,0,0)\oplus R(0,0,1,0)\oplus\{(0,f_1,0,f_3):f_1\equiv f_3\ (2)\}$, $L_V/L_S\cong R/\varpi^2$ (not $(R/\varpi^2)^2$), and $e^{\min}(V,\mathbf 1_{\{|x|\equiv c(4)\}})=0$ for $c\in\{0,2\}$ (still $2$ for $c\in\{1,3\}$, and $a_{\max}=2$). The proof's argument for class $0$ uses $e_{1235}$, which needs $n\ge5$. Superseded by [[S0242]] (same statement for $n\ge5$, with the $n=4$ exception recorded).

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 referee 08 (`attacks/round25-exchange/08-referee-01.md` §8): wrong range ($n=4$ fails in three clauses), correct for $n\ge5$. Deprecated and superseded by S0242.
