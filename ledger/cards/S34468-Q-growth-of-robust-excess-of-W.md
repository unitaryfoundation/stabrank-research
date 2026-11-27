---
id: S34468
aliases: [S34468]
kind: question
title: Q - is the robust excess chi^(2)(W_b) - ceil(b/2) unbounded, and is its growth linear (lambda^(2) > 1/2)?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33862, S34460]
related: [S33863, S34462, S34463, S34464, S34466, S34467]
proofs: []
referees: []
superseded_by:
tags: [W-state, robust-rank, question, lower-bound]
lean:
statement_sha: 4e677ccbd003b6f6
---

## Statement

Let $D(b)=\chi^{(2)}(W_b)-\lceil b/2\rceil$. (i) Is $\sup_bD(b)=\infty$? (ii) Is there $c>0$ with $D(b)\ge cb$ for all large $b$, i.e. $\lambda^{(2)}>\frac12$?

## Description

Known (line 59):
- $D(3)=1$; $D(b)=2$ for $4\le b\le7$ ([[S34462]], [[S34463]]); $D(b)\ge2$ for all $b\ge4$.
- $D$ is nondecreasing on each parity class, and $\frac12\le\lambda^{(2)}\le\frac56$.

By [[S34460]] (d), (ii) is equivalent to $\lambda^{(2)}>\frac12$. A negative answer to (i) forces the rigid families of [[S34466]] for all large $b$. (ii) is a step toward Q4 ([[S33863]]), which concerns $\lambda^{(3)}>1$; Q4 itself is false at $A=2$. The robust peel only gives $D(b)\ge D(b-2)$, so a proof of (i) needs peel steps that kill two members.

## Evidence

`attacks/round52-first-rungs/59-robust-rank-W.md`, Section 2.

## History

- 2026-11-22 created in round 52 by line 59.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
