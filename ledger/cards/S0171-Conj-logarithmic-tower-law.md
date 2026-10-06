---
id: S0171
aliases: [S0171]
kind: conjecture
title: logarithmic tower law: rank-attaining decompositions have depth e <= 2 log_2 |W_{e-1}|
status: refuted
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0056, S0164, S0165]
related: [S0112, S0106, S0170, S0057]
proofs: [attacks/round26-towers/02-tall-towers.md]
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

Refuted in its literal (presented-depth) form by [[S0383]] (round 26 route 02, §2 Prop 2.1/Cor 2.2): the perturbed deep chain $t=\mathbf 1_{H_0}+\sum k_ls_l$ ($k$ integral, from [[S0380]]) has a rank-attaining decomposition of depth $e=2L$ with $|W_{e-1}|=2L$, and $2L>2\log_2(2L)$ for $L\ge3$. Its $e^{\min}$ is $0$ ($\mathbf 1_{H_0}\in L_S(V)$), so only the every-presented-decomposition form fails. The corrected (exchange-stable, $e^{\min}$) form is equivalent to $A(M)\le2\log_2M$: [[S0384]].

## History

- 2026-10-02 created in round 25 by agent 04.
- 2026-10-03 the implication to [[S0045]] is carded as [[S0358]].
- 2026-10-05 refuted (literal form) by S0383, round 26 route 02; corrected exchange-stable form is S0384.
