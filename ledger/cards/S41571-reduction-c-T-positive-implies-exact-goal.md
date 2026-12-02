---
id: S41571
aliases: [S41571]
kind: theorem
title: reduction - c_T > 0 (S41570) implies the exact form of the goal S0023
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0300]
assumes: []
concludes: []
related: [S0023, S41569, S41570]
proofs: [attacks/round64-spectral-point/01-liu-zhou-analysis.md]
referees: [attacks/auto-S41569-referee-liu-zhou-chain/05-referee-S41571.md]
superseded_by:
tags: [reduction, T-state, lower-bound, goal, round64]
lean:
statement_sha: 5d9f1365fbff4b80
---

## Statement

If $c_T>0$ ([[S41570]]), then for every $\epsilon>0$ there is $n_0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all $n\ge n_0$. This is the exact form of [[S0023]]; nothing is claimed for $\chi_\delta$.

## Description

Proof. $\chi(T^{\otimes n})\ge2^{c_Tn}$ for every $n$ ([[S0300]]: $c_T$ is an infimum), and $2^{c_Tn}\ge n^{2+\epsilon}$ once $n/\log_2n\ge(2+\epsilon)/c_T$.

The implication now supplies the final step in the proof of [[S0023]]. The fixed-error question has its own goal [[S41800]].

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 0.

## History

- 2026-11-26 created.
- 2026-11-27 The hypotheses were discharged. The application of this implication, including its proved hypotheses, is recorded in the dependencies of [[S0023]].
- 2026-12-02 referee (`attacks/auto-S41569-referee-liu-zhou-chain/05-referee-S41571.md`, fresh-context subagent, agent B's pull request 28): Correct. Remark: the sealed Statement of [[S0023]] also names the $\chi_\delta$ version, and this card covers only the exact clause; that clause is the separate goal [[S41800]], as the Description of [[S0023]] says. Status set to refereed.
