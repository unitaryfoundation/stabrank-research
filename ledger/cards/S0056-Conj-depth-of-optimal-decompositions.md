---
id: S0056
aliases: [S0056]
kind: conjecture
title: Conj 10.7a: rank-attaining decompositions have depth <= C M^theta, theta < 3/10
status: stated
priority: parked
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041]
related: [S0055, S0045, S0057, S4234]
tags: [exact, 2-adic, open, restatement-risk]
statement_sha: caee8d0d64432639
---

## Statement

Every rank-attaining exact decomposition of $\mathbf 1_{\Lambda_5}$ with $M$ pieces has 2-adic depth at most $CM^\theta$ for some $\theta<3/10$.

## Description

With [[S0054]] this implies the goal [[S0045]]. Coordinator's caution: it is as hard as the goal (a depth bound for optimal decompositions is the goal in disguise), so it is a target shape, not a route. The concrete sub-question is an exchange/optimality lemma ([[S0057]]). Numerics that would inform it (depth of known optimal decompositions of small $D^n_k$ and of the images of $T^{\otimes6},T^{\otimes7}$ under [[S0043]]) need the user's OK for computation.

## Evidence

`attacks/round24-k5/REPORT.md` (Route 10 hand-back).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-03 Proposition 10.7b, the implication to [[S0045]], is carded as [[S0357]] (refereed).
- 2026-10-31 The sealed conjecture invokes nothing of S0054; the implication is S0357. Edge dropped, S4234 kept as context; attacks/round36-referee/Y7-report.md.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
