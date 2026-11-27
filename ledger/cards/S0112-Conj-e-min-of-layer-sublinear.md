---
id: S0112
aliases: [S0112]
kind: conjecture
title: Conj 10.7a for e_min: e_min(1_{Lambda_5}) <= C M^theta, theta < 3/10, M = chi(D^n_5)
status: stated
priority: parked
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0041, S0001]
related: [S0056, S0057, S0111, S0106]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, open]
statement_sha: e47fbe9cb45f714a
---

## Statement

There are $C$ and $\theta<\frac3{10}$ such that for all $n$, $e^{\min}(\mathbf 1_{\Lambda_5})\le C\,\chi(D^n_5)^\theta$: some rank-attaining stabilizer span $V\ni\mathbf 1_{\Lambda_5}$ has $\varpi^{e}\mathbf 1_{\Lambda_5}\in L_S(V)$ with $e\le C\chi(D^n_5)^\theta$.

## Description

The exchange reading of Conj 10.7a ([[S0056]]): the deep chain ([[S0055]]) refutes the basis-wise version but not this one, since $e^{\min}$ is a lattice invariant ([[S0101]]). Implies the goal [[S0045]] through [[S0111]]. Weaker sufficient forms: $e^{\min}(\mathbf 1_{\Lambda_5})\le\frac15n^{3/5-\epsilon}$, or $a_{\max}(V)\le CM^\theta$ for one optimal span. The lattice structure alone cannot prove it (no universal bound below $M\log M$ is known, [[S0106]]); minimality must enter through compression (route 03).

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` §6.

## History

- 2026-10-02 created in round 25 by agent 01.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
