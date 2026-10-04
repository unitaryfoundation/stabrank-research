---
id: S0171
aliases: [S0171]
kind: conjecture
title: logarithmic tower law: rank-attaining decompositions have depth e <= 2 log_2 |W_{e-1}|
status: stated
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0056, S0164, S0165]
related: [S0112, S0106, S0170, S0057]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, conjecture, exchange]
statement_sha: 0caee84f6d5d0981
---

## Statement

Every rank-attaining exact decomposition $t=\sum_{l\le M}b_ls_l$ of an integral vector $t$ with 2-adic depth $e\ge1$ satisfies $e\le2\log_2|W_{e-1}|\le2\log_2M$, where $W_{e-1}=\{l:v(b_l)<0\}$ is the deep web ([[S0164]]).

## Description

The tower form of Conj 10.7a ([[S0056]]) with an explicit constant: by Prop 10.7b (log form) it implies $\chi(D^n_5)=\Omega((n/\log n)^5)$. It is consistent with every known hereditarily rigid example (sieve pair, rigid tower [[S0105]], quadric Hadamard towers [[S0170]], all with equality or better) and with the exclusion of the deep chain ([[S0165]], carries of rank 1). A proof must show that nested classes with rank-attaining carries force $|J_j|$ to grow geometrically, or that single classes have lattice exponent $\le2\log_2|J_0|$ when their carry is rank-attaining (the minimality-restricted form of [[S0106]]).

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` Conj 3.9a.

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-03 the implication to [[S0045]] is carded as [[S0358]].
