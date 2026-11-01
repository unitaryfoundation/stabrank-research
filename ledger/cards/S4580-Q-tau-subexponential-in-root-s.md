---
id: S4580
aliases: [S4580]
kind: question
title: Q - is the conditioning number tau(V) of a span of s full-support phases at most 2^(s^c) for some c < 1/2
status: stated
priority: high
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4547]
assumes: []
concludes: []
related: [S0023, S0067, S0046, S2301, S2305, S2322, S4541, S4552, S4545, S4564]
proofs: []
referees: []
superseded_by:
tags: [question, conditioning, extent, full-support]
lean:
statement_sha: c2b98ec039e4cad3
---

## Statement

Is there $c<\frac12$ with $\tau(V)\le2^{O(s^c)}$ for every span $V$ of $s$ full-support phases, with $\tau$ as in [[S4547]]?

## Description

A yes gives the goal S0023. By [[S4547]](1) every vector of $V$ has $\xi\le\tau(V)$, so $\|P_V\phi\|^2\le\tau(V)F(\phi)$. Through the reduction of S2322, a list of $t$ stabilizer states with $\|P_VT^{\otimes n}\|^2\ge1-\delta^2$ then has $t\ge n^{1/c-o(1)}$, exact and robust.

The form with $\lambda^*(V)$ in place of $\tau(V)$ is false for every $c<1$ by S4541, which is why the superspace $W$ is needed. On product phases $\log_2\tau$ is polylogarithmic (S4545). A polynomial bound $\tau(V)\le s^a$ would give capture exponent $a$, and S4532 forces $a>2.137$; at $k=5$ the Dicke line needs $a<\frac52$. It is not known if $\tau$ is bounded by a function of $\xi_V$ and $s$.

## Evidence

`attacks/round40-conditioning/M01-report.md`.

## History

- 2026-10-31 created in round 40 by the coordinator from the replacement target of line M01.
