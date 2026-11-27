---
id: S34467
aliases: [S34467]
kind: question
title: Q - is chi^(2)(W_8) = 6? A yes gives lambda^(2) <= 3/4
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33862, S34460]
related: [S34462, S34463, S34464, S34468]
proofs: []
referees: []
superseded_by:
tags: [W-state, robust-rank, exact-values, question]
lean:
statement_sha: 37ddf98978e5465a
---

## Statement

Is there a multiset of $6$ stabilizer states on $8$ qubits such that $W_8$ lies in the span of every $5$ of them?

## Description

Known $\chi^{(2)}(W_8)\in\{6,7\}$: the lower bound is [[S34462]], the upper bound $\chi^{(2)}(W_6)+\chi^{(2)}(W_2)=5+2$. A yes gives $\lambda^{(2)}\le\frac12+\frac28=\frac34$, the first robust slope below $\frac56$ (since $D+1$ is subadditive and even blocks lose no parity, [[S34460]] (d)). A no gives $D(8)=3$, the first growth of the robust excess. Partial information: the triple-block scheme of [[S34464]] (c) with triples $3+3$ and anchors $7,8$ needs $7$. The finite check is outside the no-computation rule of round 52.

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Sections 1.5 and 2.

## History

- 2026-11-22 created in round 52 by line 59.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
