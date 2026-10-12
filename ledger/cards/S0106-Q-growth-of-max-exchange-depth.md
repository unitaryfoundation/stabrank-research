---
id: S0106
aliases: [S0106]
kind: question
title: growth of sup{a_max(V) : dim V = M} over stabilizer-spanned spaces: log M, M^theta, or M?
status: deprecated
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0100, S0103, S0105]
related: [S0057, S0107, S0664, S0392]
proofs: []
referees: []
superseded_by: S0664
tags: [exact, 2-adic, exchange, open]
statement_sha: d16ed71bb925cf4f
---

## Statement

Determine the growth of $A(M)=\sup\{a_{\max}(V):\ V\ \text{stabilizer-spanned},\ \dim V=M\}$, i.e. of the largest exchange-minimal depth of an integral vector in an $M$-dimensional stabilizer span. Known: $\log_2M\le A(M)\le M\log_2M$. Equivalently: how divisible can a vector $\phi\in R^{2^n}$ be against every stabilizer state of an $M$-dimensional stabilizer span while being a unit against one of its integral vectors?

## Description

The universal form of the exchange question. A super-logarithmic example must be lattice-rigid, non-tower, and have the profile of [[S0107]]; rigid spans (route 02) are the extreme case. Includes as a sub-question the exchange depth of Kerdock/MUB clusters on one flat (route file Question 4.7).

## Evidence

`attacks/round25-exchange/01-basis-exchange.md` Question 2.4, §3.

## History

- 2026-10-02 created in round 25 by agent 01.
- 2026-10-05 claimed by round 26 route 04 (`attacks/round26-towers/00-brief.md`).
- 2026-10-10 answered in round 29 route 03 (referee route 12): the growth is linear up to a logarithm, $M/2-1\le A(M)\le M\log_2M$ ([[S0664]], [[S0103]]); the notation card is [[S0392]]. Question deprecated, superseded by [[S0664]]. Open remainder: the exact constant ($A(M)/M$) and the $0/1$ rank-attaining form [[S0670]].
