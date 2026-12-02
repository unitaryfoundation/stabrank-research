---
id: S43106
aliases: [S43106]
kind: conjecture
title: Conj FID_3 - stabilizer fidelity of degree 3, F(v) >= A^(-1) chi(v)^(-3) for every unit vector v
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S43105-degree-thresholds
uses: [S0001, S0040]
related: [S43105, S43021, S43108, S43110, S41480, S42132]
proofs: []
referees: []
superseded_by:
tags: [fidelity, rank-extent, conjecture, open, NORM-BASED]
lean:
statement_sha: cad57895d33b7903
---

## Statement

There is a constant $A\ge1$ such that every unit vector $|v\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, satisfies $F(|v\rangle)\ge A^{-1}\chi(|v\rangle)^{-3}$, with $F$ the stabilizer fidelity of [[S0040]] and $\chi$ the stabilizer rank of [[S0001]].

## Description

A positive answer gives the goal [[S43105]] ([[S43107]]): $c_T\ge\log_2(4-2\sqrt2)/3=0.07615$. A fidelity bound of degree $D$ gives $c_T\ge\log_2(4-2\sqrt2)/D$, which reaches $0.07$ exactly when $D\le3.2635$; 3 is the largest integer degree. It is the degree-3 case of the question [[S43021]] (FID_poly), and it is implied by the rank-extent conjecture of degree 3 [[S43110]] ([[S43111]]).

Where it sits:
- **Lower floor.** The Kerdock multiplexer of [[S41480]](1) has $F\le\frac1s+2^{-m}$ at rank $s$, so no degree below 1 is admissible. The window is $[1,3.26]$. The floor is probably $\log_2(12/5)=1.263$: the rank-2 state of [[S42214]] has $F=5/12$. That floor would follow if $F$ is multiplicative on products of states of at most three qubits (recalled from Bravyi et al., arXiv:1808.00128; not checked here).
- **Relation to SRE_5.** Through $\Psi_2\ge F^4$ it gives only stabilizer-Renyi degree 12, and no implication between it and SRE_5 [[S43108]] is known in either direction.

## Evidence

`attacks/auto-S43105-degree-thresholds/README.md#01-thresholds`.

## History

- 2026-12-02 stated by agent D (claim S43105, PR 104).
