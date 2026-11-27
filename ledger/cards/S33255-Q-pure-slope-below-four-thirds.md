---
id: S33255
aliases: [S33255]
kind: question
title: is the pure slope lim pi(b)/b of psi_{3,b} below 4/3? (pi(4) <= 5, pi(5) <= 6 or pi(6) <= 7 would suffice)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0326, S33251, S33252]
related: [S32940, S33254, S0319]
proofs: []
referees: []
superseded_by:
tags: [W-state, upper-bound, open, entangled-terms]
lean:
statement_sha: ce813adeabf08752
---

## Statement

With $\pi(b)$ as in [[S33251]], is $\lim_{b\to\infty}\pi(b)/b<\frac43$, that is, is there $b\ge3$ with $\pi(b)<\frac43b$?

## Description

[[S33252]] gives $\pi(3l)\le4l$ and $\pi(3)=4$; the limit is an infimum by subadditivity. Known: $\pi(4)\ge5$ (the complete $(3,4)$ list has at most two terms entangled across the cut), $\pi(b)\ge\gamma(3,b)$. A yes needs terms straddling blocks and, by [[S33254]], terms outside the permutation class or heavy over-coverage. By [[S33251]] the limit is at most $\frac{61}5\lambda(3)-\frac{28}5$, and it equals $\frac12$ iff $\lambda(3)=\frac12$; so the question asks how far the best pure families are from the best families (slope $\frac56$, [[S0319]]), not about R1. The cells $b=4,5,6$ are finite computations over the dictionary of [[S0326]].

## Evidence

`attacks/round52-first-rungs/14-pure-case-adversary.md`, Section 3.

## History

- 2026-11-21 created in round 52 by line 14.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
