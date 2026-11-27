---
id: S41571
aliases: [S41571]
kind: theorem
title: reduction - c_T > 0 (S41570) implies the exact form of the goal S0023
status: proved
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0300]
assumes: [S41570]
concludes: [S0023]
related: [S41569]
proofs: [attacks/round64-spectral-point/01-liu-zhou-analysis.md]
referees: []
superseded_by:
tags: [reduction, T-state, lower-bound, goal, round64]
lean:
statement_sha: 5d9f1365fbff4b80
---

## Statement

If $c_T>0$ ([[S41570]]), then for every $\epsilon>0$ there is $n_0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all $n\ge n_0$. This is the exact form of [[S0023]]; nothing is claimed for $\chi_\delta$.

## Description

Proof. $\chi(T^{\otimes n})\ge2^{c_Tn}$ for every $n$ ([[S0300]]: $c_T$ is an infimum), and $2^{c_Tn}\ge n^{2+\epsilon}$ once $n/\log_2n\ge(2+\epsilon)/c_T$.

A trivial link, carded so that the chain [[S41562]], [[S41563]], [[S41564]] $\to$ [[S41565]] $\to$ [[S41570]] $\to$ [[S0023]] appears in the Weights. It is far stronger than goal strength: the goal asks for $n^{2+\epsilon}$, the hypothesis gives $2^{\Omega(n)}$.

## Evidence

`attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 0.

## History

- 2026-11-26 created.
