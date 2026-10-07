---
id: S0585
aliases: [S0585]
kind: definition
title: A_01(M) - the worst exchange-minimal depth of a 0/1 target of stabilizer rank M
status: stated
priority: normal
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0392]
related: [S0386, S0381, S0584, S0587, S0588]
proofs: []
referees: []
superseded_by:
tags: [definition, 2-adic, exchange, lattice, 0/1-target]
statement_sha: c1763364c8fef5dd
---

## Statement

For $M\ge1$ let
$$A_{01}(M)=\sup\{e^{\min}(t):\ n\ge1,\ t\in\{0,1\}^{2^n},\ \chi(t)=M\},$$
with $e^{\min}(t)$ the exchange-minimal depth over all rank-attaining stabilizer spans ([[S0100]]). Then $0\le A_{01}(M)\le A(M)$ ([[S0392]]), since every rank-attaining span $V$ of $t$ has $e^{\min}(V,t)\le a_{\max}(V)\le A(M)$.

## Description

Notation card split off from the question [[S0386]] (is $A_{01}(M)\le CM^\theta$ with $\theta<3/10$, and is $A_{01}=A$?) so that theorems about the symbol $A_{01}(M)$ ([[S0584]], [[S0587]]) do not inherit the open status of the question. The $0/1$ constraint is what the generic-perturbation argument behind $A(M)$ ([[S0381]]) destroys, so $A_{01}<A$ is conceivable. Known: $A_{01}(2)=2$ (mod-4 indicator, [[S0182]]), $A_{01}(3)=2$ ([[S0584]]); $A_{01}(4)\in[0,A(4)]$ with $A(4)\ge4$ is the first open value ([[S0588]]). The layer $\mathbf 1_{\Lambda_5}$ is a $0/1$ target, so $e^{\min}(\mathbf 1_{\Lambda_5})\le A_{01}(\chi(D^n_5))$ ([[S0587]]).

## Evidence

`attacks/round28-amax/03-target-relative.md` §1, §4.

## History

- 2026-10-06 created in round 28 route 03.
