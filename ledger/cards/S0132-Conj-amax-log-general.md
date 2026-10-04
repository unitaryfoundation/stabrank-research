---
id: S0132
aliases: [S0132]
kind: conjecture
title: Conj: sup of a_max over all stabilizer-spanned V of dimension M is Theta(log M) (implies the goal)
status: stated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0100]
related: [S0106, S0131, S0112, S0056, S0045]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, open, restatement-risk]
statement_sha: 0eed20814990751e
---

## Statement

There is $C$ such that every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ of dimension $M$ has $a_{\max}(V)\le C\log_2M$ ([[S0100]]); equivalently every integral $t\in V$ has exchange depth $e^{\min}(V,t)\le C\log_2M$ for some stabilizer basis of $V$.

## Description

The general (non-rigid) form of [[S0131]], the "log" answer to [[S0106]]. Lower bound $2\log_2M$ ([[S0125]]), upper bound $M\log_2M$ (round 25 route 01 Prop 2.1). **Warning:** it is at least as hard as the goal: applied to a rank-attaining span of $\mathbf 1_{\Lambda_5}$ it gives [[S0112]] in log form, hence (W) of round 25 route 01 Thm 6.2 and the goal [[S0045]] (even $\chi(D^n_5)=\Omega((n/\log n)^5)$), without using minimality. So either it is false (a lattice-rigid deep web with thin phase pattern exists, see [[S0107]]) or it proves the goal; route 02 found no counterexample among the known mechanisms, all of which are shallow after exchange.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Conj 4.9 and the status of S0106 in §4.3.

## History

- 2026-10-02 created in round 25 by agent 02.
- 2026-10-03 the implication to [[S0045]] is carded as [[S0360]].
