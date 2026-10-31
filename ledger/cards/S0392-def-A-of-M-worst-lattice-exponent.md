---
id: S0392
aliases: [S0392]
kind: definition
title: A(M) - the worst lattice exponent over stabilizer spans of dimension M
status: stated
priority: normal
date: 2026-10-06
round: attacks/round27-genericity
uses: [S0100, S4180]
related: [S0106, S0381, S0382, S0384, S0421, S0422, S0426]
proofs: []
referees: []
superseded_by:
tags: [definition, 2-adic, exchange, lattice]
statement_sha: 93a10bf9077b0581
---

## Statement

For $M\ge1$ let
$$A(M)=\sup\{a_{\max}(V):\ n\ge1,\ V\subseteq\mathbb Q(i)^{2^n}\ \text{stabilizer-spanned},\ \dim V=M\},$$
where $a_{\max}(V)=\max_{t\in L_V}e^{\min}(V,t)$ is the exponent of the finite $R$-module $L_V/L_S(V)$ ([[S0100]], [[S0103]]). It is finite: $A(M)\le M\log_2M$ ([[S0103]]).

## Description

Notation card, split off from the question [[S0106]] (growth of $A(M)$) so that theorems which only use the symbol $A(M)$ ([[S0381]], [[S0382]], [[S0384]], [[S0421]], [[S0422]]) do not inherit the open status of that question through `uses:`. Known values: $A(1)=0$, $A(2)=A(3)=2$, $A(4)\ge4$ ([[S0421]]); $A$ is nondecreasing ([[S0422]]); conjectured $A(M)\le2\log_2M$ ([[S0426]]).

## Evidence

Definitions in `attacks/round25-exchange/01-basis-exchange.md` and `attacks/round26-towers/02-tall-towers.md` (notation paragraph). Created on the recommendation of both round-27 referees (`attacks/round27-genericity/01-referee-A.md`, `02-referee-B.md`).

## History

- 2026-10-06 created by the coordinator in round 27 (ledger hygiene; no mathematical content beyond S0100/S0103).
- 2026-10-30 Edge S0103 re-pointed to S4180: $a_{\max}=\max_te^{\min}$ and $A(M)\le M\log_2M$ stand; the sealed Statement still names S0103; see attacks/round36-referee/Y2-report.md.
