---
id: S0103
aliases: [S0103]
kind: proposition
title: Smith bounds: e_min(V,t) <= a_max(V) <= min_{B,X} v(det E[X,B]) <= M log2 M; zero iff F2-rank of all flats is M
status: refuted
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0101]
related: [S0053, S4180]
proofs: [attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round25-exchange/08-referee-01.md]
superseded_by: S4180
tags: [exact, 2-adic, exchange, smith-normal-form]
statement_sha: b7525e9b550bc3c7
---

## Statement

For every stabilizer-spanned $V$ of dimension $M$ and $t\in L_V$: $e^{\min}(V,t)\le a_{\max}(V)\le\ell(V)=\min_{B,X}v(\det E[X,B])\le\min_B\min_X\sum_{x\in X}\log_2\mu_B(x)\le M\log_2M$, where $B$ ranges over stabilizer bases, $X$ over $M$-subsets of points, $E[X,B]$ is the evaluation minor and $\mu_B(x)$ the number of supports of $B$ through $x$; $a_{\max}(V)=\max_{t\in L_V}e^{\min}(V,t)$; and the number of vanishing elementary divisors is $\rho_2(V)=\dim_{\mathbb F_2}\mathrm{span}\{\mathbf 1_A:\tau\mathbf 1_A\in\Sigma(V)\}$, so $e^{\min}(V,\cdot)\equiv0$ iff $\rho_2(V)=M$.

## Description

Smith normal form of the incidence matrix of all stabilizer rays of $V$ over the DVR, plus Hadamard with $v(z)\le2\log_2|z|$. Extends Prop 10.5 of route 10 ([[S0053]]) from one basis to the whole span. No better universal bound is known; it is sharp at the $\log$ scale by [[S0105]].

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Prop 2.1.

Referee fix (08, §3): in the Hadamard clause "$\le\min_B\min_X\sum_{x\in X}\log_2\mu_B(x)$" the row set $X$ must range over $M$-subsets with $E[X,B]$ **nonsingular** (over all $M$-subsets the minimum can be $0$ while $\ell(V)>0$, e.g. a rigid same-flat pair on $A$ plus $\mathbf 1_C$ with $C$ disjoint from $A$, $|C|\ge3$, $X\subseteq C$). Since a basis always has a nonsingular $M\times M$ minor, the bound $M\log_2M$ and all other clauses are unaffected.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N35.md`, under this card.

## History

- 2026-10-02 created and proved in round 25 by agent 01.
- 2026-10-02 refereed by agent 08 (`attacks/round25-exchange/08-referee-01.md` §3): Correct after the fix recorded in Evidence (nonsingular $X$); elementary divisors of $E_\Sigma$ identified with those of $L_V/L_S(V)$ via saturation; $\mathbb F_2$-rank clause re-derived. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N35.md`): Wrong. Link $\ell(V)\le\min_B\min_X\sum\log_2\mu_B$ is false for all $M$-subsets $X$ as sealed: an explicit $n=3$, $M=3$ span has $\ell\ge1$ and sum $0$. True for nonsingular minors. |
- 2026-10-30 Refuted: the Hadamard link over all $M$-subsets $X$ fails at $n=3$, $M=3$ (attacks/round36-referee/referee-N35.md Section 4); it holds for nonsingular minors, see S4180 and attacks/round36-referee/Y2-report.md.
