---
id: S0187
aliases: [S0187]
kind: question
title: Q: least dimension of a stabilizer-spanned V with a_max(V) >= 3; is a_max <= floor(log2 dim V) + 1
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0183]
related: [S0105, S0106, S0057]
proofs: [attacks/round26-towers/04-exchange-depth-growth.md]
referees: []
superseded_by: S0421
tags: [exact, 2-adic, exchange, lattice, open]
statement_sha: c6cd86ae6907ea0e
---

## Statement

What is the least $M$ such that some stabilizer-spanned $V$ of dimension $M$ has $a_{\max}(V)\ge3$ (route 01 Def 2.0)? By [[S0183]] $M\ge4$, and route 01's rigid tower $V_1^{\otimes3}$ gives $M\le8$. More generally, is $a_{\max}(V)\le\lfloor\log_2\dim V\rfloor+1$ for every stabilizer-spanned $V$?

## Description

The small-rank exchange lemma says depth is a lattice phenomenon up to dimension $3$ with bound $2$; the tower shows $\log_2M$ is attainable. The first place where minimality could matter for the depth of rank-attaining decompositions is the least $M$ with $a_{\max}\ge3$. Candidates to test: $4$-dimensional same-flat spans $\{1,\tau,\bar\tau,\tau'\}$ and the tower $V_1^{\otimes2}$ ($a_{\max}=2$). A positive answer to the second question would be the logarithmic law of route 01 Question 2.4 ([[S0106]]) in sharp form.

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` Question 6.2.

Answered by [[S0421]] (round 26 route 04): the least $M$ is $4$ ([[S0183]] gives $\ge4$; the sieve tower square $V_2^{\otimes2}$ of [[S0125]] has $\dim4$ and $a_{\max}=4$, recomputed exactly by `scripts/r26_04_s0187.py`), and $a_{\max}\le\lfloor\log_2\dim V\rfloor+1$ is false ($a_{\max}(V_2^{\otimes m})=2m$). The right sharp question is $A(M)\le2\log_2M$ ([[S0384]]).

## History

- 2026-10-02 created in round 25 by agent 05.
- 2026-10-05 claimed by round 26 route 04 (`attacks/round26-towers/00-brief.md`).
- 2026-10-05 answered by S0421, round 26 route 04.
- 2026-10-05 coordinator: status set to deprecated with superseded_by S0421 (the builder does not allow a question to be proved; an answered question is closed by its answer card).
