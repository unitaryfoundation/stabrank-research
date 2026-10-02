---
id: S0107
aliases: [S0107]
kind: proposition
title: anatomy of the deep web of a lattice-maximal basis (profile of any counterexample to a log exchange law)
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101, S0102, S0103, S0053]
related: [S0106, S0057]
proofs: [attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round25-exchange/08-referee-01.md]
superseded_by: S0241
tags: [exact, 2-adic, exchange, structure]
statement_sha: 9545f7cc80065183
---

## Statement

Let $B$ be a lattice-maximal basis of $V$, $t\in L_V$ with $e=e^{\min}(V,t)>0$, $t=\sum_Bb_ss$, and $W=\{s:v(b_s)<0\}$ the deep web, $t_W=\sum_Wb_ss$, $V_W=\mathrm{span}W$. Then: (1) $t_W$ is integral, $W$ is lattice-maximal for $V_W$ and $e=e^{\min}(V_W,t_W)\le a_{\max}(V_W)\le a_{\max}(V)$; (2) every point of $\bigcup_WA_s$ lies in at least two supports of $W$, and if $e>2$ some point lies in at least three; (3) writing $\varpi^et_W=\sum_Wg_ss$ with $g\in R^W$, the states with unit $g_s$ form a nonempty set $W_0$ whose flats cover every point an even number of times (an $\mathbb F_2$-dependence); (4) every nonsingular $|W|\times|W|$ minor of the evaluation matrix of $W$ has valuation $\ge e$, so $\sum_{x\in X}\log_2\mu_W(x)\ge e$ for every row basis $X$; (5) there is $\phi\in R^{2^n}$ with $\phi(s)\in\varpi^eR$ for all $s\in\Sigma(V_W)$ and $\phi(t_W)$ a unit.

## Description

What a counterexample to "$e^{\min}(V,t)\le C\log\dim V$" must look like after passing to its deep web: lattice-rigid (every stabilizer state of $V_W$ is an $R$-combination of $W$), a $2$-cover with an even $\mathbb F_2$-dependent sub-cover, deep incidence minors, a universal test vector; by [[S0104]] also non-tower. The deep chain satisfies all but lattice-rigidity; the rigid tower satisfies all with $e=\log_2m$. Uses Prop 10.3 of [[S0053]] for the multiplicity-$\le2$ case.

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 3.1 and its Reading.

**Referee 08 (§6): items (1)--(4) are correct (re-derived; (2) uses Prop 10.3's propagation with an integral right side); item (5) is false.** Counterexample: $V=V_1^{\otimes4}$ ([[S0105]]), $t=2t_1^{\otimes4}$, $e=2$, $W$ = all $16$ product states (coefficients $\pm2\varpi^{-4}$), $t_W=t$, and $\phi(t_W)=2\phi(t_1^{\otimes4})$ is never a unit. Correct form: there is $\psi\in R^{2^n}$ with $\psi(t_W)\ne0$ and $\min_{s\in\Sigma(V_W)}v(\psi(s))\ge e+v(\psi(t_W))$; a unit-normalised certificate exists iff $t_W\notin\varpi L_{V_W}+\{x\in V_W:\varpi^{e-1}x\in L_W\}$ ([[S0240]]). Superseded by [[S0241]], which repeats (1)--(4) and corrects (5).

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 referee 08 (`attacks/round25-exchange/08-referee-01.md` §6): (1)--(4) Correct, (5) Wrong (inherits the error of S0102). Statement at fault in (5), so deprecated and superseded by S0241.
