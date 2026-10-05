---
id: S0155
aliases: [S0155]
kind: theorem
title: the exchange hypothesis E*: a depth bound f(|W|) for totally deep exchange-stable webs gives e_min(t) <= f(chi(t)); polynomial f gives the goal, log f gives (n/log n)^5
status: refereed
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0043, S0052, S0054, S0100, S0111, S0150, S0151, S0152]
related: [S0057, S0156, S0157, S0045, S0056, S0112, S0381]
proofs: [attacks/round25-exchange/03-compression.md]
referees: [attacks/round26-towers/05-referee-r25-03.md]
superseded_by:
tags: [exact, 2-adic, exchange, reduction]
statement_sha: 25fa57c26fdcd24c
---

## Statement

Let $f$ be nondecreasing and suppose (E$^\ast_f$): every totally deep exchange-stable rank-attaining decomposition $t^\ast=\sum_{l\in W}b_ls_l$ of an integral $t^\ast$ ([[S0150]]) has depth $\le f(|W|)$. Then $e^{\min}(t)\le f(\chi(t))$ for every integral $t$. In particular (E$^\ast_f$) with $f(m)=Cm^\theta$, $\theta<3/10$, implies [[S0112]] and hence $\chi(D^n_5)\ge n^{2+\epsilon}$ ([[S0045]]) and $\chi(T^{\otimes m})=\Omega(m^{2+\eta})$ ([[S0043]]); with $f(m)=C\log_2m+C'$ it implies $\chi(D^n_5)=\Omega((n/\log n)^5)$.

## Description

Prop 4.1 of route 03: [[S0152]] gives $e^{\min}(t)=e(b|_W)\le f(|W|)\le f(\chi(t))$; then route 01's Thm 6.2 / Cor 6.3 ([[S0111]], [[S0112]]) with the exact residual [[S0054]] and Prop 10.7b ([[S0056]]). The quantifiers are: one exchange-stable decomposition of $\mathbf 1_{\Lambda_5}$, its single deep sub-web (whose sum carries almost all layer points, so no "few layer points" hypothesis is available or needed), one threshold $T\le n^{3/5-\epsilon'}$, high depth only. Cone-local hypotheses cannot replace it ([[S0158]]). The layer enters only through the closure cost in [[S0054]], as the user's linear-horizon theorem requires.

## Evidence

`attacks/round25-exchange/03-compression.md` §4, Prop 4.1 and the quantifier discussion.

Referee (round 26 route 05, `attacks/round26-towers/05-referee-r25-03.md`) §4: Correct after fixes. F1: read $f\ge0$ (or the conclusion for $t$ with $e^{\min}(t)>0$); for nondecreasing $f$ with $f(1)<0$ the first clause fails at stabilizer states although (E$^\ast_f$) can hold. All uses have $f\ge0$. The log clause follows from S0052 (route-24 Thm 4.2) directly, not from the conjecture card S0056; the polynomial clause follows from S0111 or directly from S0052. Dependencies corrected: S0045, S0112 (conclusions) and S0056 (a conjecture card cited for a proposition proved elsewhere) moved from `uses:` to `related:`; S0052, S0151 added. Referee note (§13): with S0381, (E$^\ast_f$) is equivalent to $A(M)\le f(M)$, a statement about Smith exponents of stabilizer spans; the Description's "cannot be proved by minors alone" / route 03 Remark 3.8 overstate the role of minimality.

## History

- 2026-10-02 created and proved in round 25 by agent 03.
- 2026-10-05 refereed Correct after fixes (F1: f >= 0) by round 26 route 05 (attacks/round26-towers/05-referee-r25-03.md); uses corrected (S0045, S0056, S0112 to related; S0052, S0151 added).
