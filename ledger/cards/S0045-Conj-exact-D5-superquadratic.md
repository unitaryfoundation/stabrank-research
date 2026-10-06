---
id: S0045
aliases: [S0045]
kind: conjecture
title: exact chi(D^n_5) >= n^(2+eps)  (the working goal)
status: stated
priority: goal
date: 2026-09-29
round: attacks/round24-k5
uses: [S0001, S0004, S0041]
related: [S0043, S0023, S0054]
tags: [Dicke, exact, lower-bound, open, goal]
statement_sha: 82a605bc7c930d2f
---

## Statement

There is $\epsilon>0$ with $\chi(D^n_5)\ge n^{2+\epsilon}$ for all large $n$ (exact stabilizer rank).

## Description

By the exact transfer [[S0043]] this implies the project goal [[S0023]]. Refereed reduction: a decomposition with $\le n^{2+\epsilon}$ terms has $(1-o(1))N$ deep layer points at every $T\le n^{3/5-\epsilon}$ ([[S0054]]), so the conjecture is equivalent to a depth bound for cheap exact decompositions; depth alone is cheap ([[S0055]]), so the bound must use optimality ([[S0057]]). All known class theorems ([[S0049]], [[S0051]], [[S0052]], [[S0053]]) are superquadratic on their class but none covers all decompositions (padding, [[S0050]]).

## Evidence

`attacks/round24-k5/REPORT.md` (Net result).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-03 the implication to [[S0023]] is the reduction card [[S0354]] (via [[S0303]], [[S0302]]); [[S0043]] is deprecated. Reductions into this card: [[S0111]] from [[S0112]], [[S0357]] from [[S0056]], [[S0358]] from [[S0171]], [[S0359]] from [[S0157]], [[S0360]] from [[S0132]].
