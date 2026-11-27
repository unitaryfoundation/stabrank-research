---
id: S0241
aliases: [S0241]
kind: proposition
title: anatomy of the deep web of a lattice-maximal basis (corrected S0107: relative test vector in item 5)
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101, S0240, S0053, S4180]
related: [S0107, S0106, S0057, S0105, S0055]
proofs: [attacks/round25-exchange/01-basis-exchange.md, attacks/round25-exchange/08-referee-01.md]
referees: [attacks/round36-referee/referee-N85.md]
superseded_by:
tags: [exact, 2-adic, exchange, structure]
statement_sha: 56bab4b0fab03546
---

## Statement

Let $B$ be a lattice-maximal basis of $V$, $t\in L_V$ with $e=e^{\min}(V,t)>0$, $t=\sum_Bb_ss$, $W=\{s:v(b_s)<0\}$ the deep web, $t_W=\sum_Wb_ss$, $V_W=\mathrm{span}W$. Then: (1) $t_W$ is integral, $W$ is lattice-maximal for $V_W$ and $e=e^{\min}(V_W,t_W)\le a_{\max}(V_W)\le a_{\max}(V)$; (2) every point of $\bigcup_WA_s$ lies in at least two supports of $W$, and if $e>2$ some point lies in at least three; (3) writing $\varpi^et_W=\sum_Wg_ss$ with $g\in R^W$, the states with unit $g_s$ form a nonempty set $W_0$ whose flats cover every point an even number of times; (4) every nonsingular $|W|\times|W|$ minor of the evaluation matrix of $W$ has valuation $\ge e$, so $\sum_{x\in X}\log_2\mu_W(x)\ge e$ for every row set $X$ with nonsingular minor; (5) there is $\psi\in R^{2^n}$ with $\psi(t_W)\ne0$ and $\min_{s\in\Sigma(V_W)}v(\psi(s))\ge e+v(\psi(t_W))$, and a unit-normalised certificate ($\psi(\Sigma(V_W))\subseteq\varpi^eR$, $\psi(t_W)$ a unit) exists if and only if $t_W\notin\varpi L_{V_W}+\{x\in V_W:\varpi^{e-1}x\in L_W\}$.

## Description

Same as [[S0107]] except item (5), which there claimed a unit-normalised test vector unconditionally; the tower example $t=2t_1^{\otimes4}$ ([[S0105]]) refutes that ($\psi(t)$ is divisible by $2$ for every integral $\psi$). Items (1)--(4) are route 01 Prop 3.1 as refereed in `08-referee-01.md` §6 ((2) uses Prop 10.3 of [[S0053]] with an integral right side); item (5) is [[S0240]](2),(3) applied to $(V_W,t_W)$. The profile of a counterexample to a logarithmic exchange law is unchanged: lattice-rigid deep web, 2-cover with an even $\mathbb F_2$-sub-cover, multiplicity $\ge3$ if $e>2$, deep basis minors, and a relative test vector; the deep chain's $\delta_y$ ($y\in H_0$) is a unit-normalised certificate because $\mathbf 1_{H_0}$ is primitive.

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 3.1 (items (1)--(4)); `attacks/round25-exchange/08-referee-01.md` §6 (re-derivation, counterexample to the old (5), corrected (5)).

## History

- 2026-10-02 created in round 25 by referee agent 08, superseding S0107.
- 2026-10-30 Edge S0103 re-pointed to S4180: items (1) and (4) already restrict to nonsingular minors; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N85.md`): Correct. All five items re-derived: Cor 1.3 for (1), propagation with integral right side for (2), reduction mod $\varpi$ for (3), Cramer and Hadamard for (4), a Smith basis of $L_{V_W}$ over $L_W$ for (5), including the iff. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
