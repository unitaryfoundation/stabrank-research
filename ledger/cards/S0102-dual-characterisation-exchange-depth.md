---
id: S0102
aliases: [S0102]
kind: proposition
title: dual characterisation: e_min(V,t) is certified by test functionals integral on all stabilizer states of V
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101]
related: [S0054]
proofs: [attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round25-exchange/08-referee-01.md]
superseded_by: S0240
tags: [exact, 2-adic, exchange, duality]
statement_sha: 59d1673f11ec0c34
---

## Statement

For $t\in L_V$: $e^{\min}(V,t)\ge a$ if and only if there is $\phi\in R^{2^n}$ with $\langle\phi,s\rangle\in\varpi^aR$ for every stabilizer state $s\in V$ and $\langle\phi,t\rangle$ a unit; equivalently $e^{\min}(V,t)=\max\{0,\max\{-v(\phi(t)):\phi\in V^*,\ \phi(\Sigma(V))\subseteq R\}\}$.

## Description

Lattice duality over a DVR applied to $L_S(V)$. It is 07's duality for a fixed span: the closure test functions of Thm 10.1 ([[S0054]]) are divisible against all Clifford states of dimension $>T$, hence certify depth for every basis of every span at once; exchange can only change the low set $U$, never lower $\nu_T(y)$ at fixed $U$ (route file Remark 6.4).

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 1.4.

**Referee 08 (§2): the first clause ("$e^{\min}(V,t)\ge a$ if there is $\phi\in R^{2^n}$ with $\phi(\Sigma(V))\subseteq\varpi^aR$ and $\phi(t)$ a unit") holds, and the formula $e^{\min}(V,t)=\max\{0,\max\{-v(\phi(t)):\phi\in V^*,\phi(\Sigma(V))\subseteq R\}\}$ is correct; but the "only if" direction of the unit-normalised certificate is false.** Counterexample: $V=V_1^{\otimes4}$ (the rigid tower [[S0105]], $a_{\max}=4$), $t=2t_1^{\otimes4}\in L_V$: $e^{\min}(V,t)=2$, yet $\phi(t)=2\phi(t_1^{\otimes4})\in\varpi^2R$ for every $\phi\in R^{2^n}$, so no $\phi$ with $\phi(t)$ a unit exists for $a=2$ (or $a=1$). A primitive counterexample: $V=R\delta_p\oplus V_1^{\otimes4}$ ($p$ off the tower's flat), $t=\delta_p+2t_1^{\otimes4}$. The proof's extension step fails because $\varpi^a\phi$ is $R$-valued on $L_S$ but not necessarily on $L_V$ when $a<a_{\max}$. Corrected statement: [[S0240]] (relative-divisibility certificates; the unit form holds iff $t\notin\varpi L_V+\{x:\varpi^{a-1}x\in L_S(V)\}$).

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 referee 08 (`attacks/round25-exchange/08-referee-01.md` §2): Wrong in the "only if" direction of the unit-normalised clause (counterexample in Evidence); first form correct. Statement at fault, so deprecated and superseded by S0240.
