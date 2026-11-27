---
id: S0670
aliases: [S0670]
kind: question
title: Q - can a 0/1 target of stabilizer rank M have a rank-attaining span with sign-chain depth linear in M
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0585, S0662]
related: [S0663, S0665, S0386, S0587, S0588]
proofs: []
referees: []
superseded_by:
tags: [question, 0/1-target, exchange-depth, round29]
statement_sha: 7e8860659a5d5d5d
---

## Statement

Is there, for every $L$, a vector $t\in\{0,1\}^{2^n}$ with $\chi(t)=M=O(L)$ and $e^{\min}(t)\ge2L$? More narrowly, for the chain mechanism: is some two-strand chain span ([[S0662]]), or another sign-chain span with depth linear in its dimension, the rank-attaining span of a $0/1$ vector $t$ for which it realises $e^{\min}(t)$ linear in $M$? A negative answer in the form $A_{01}(M)\le CM^\theta$, $\theta<1/2$ ([[S0585]]), is what the goal route of S0587 needs.

## Description

After [[S0665]] the universal exchange laws are dead, and the deep vectors of [[S0663]] are $\pm\mathbf 1_{Z_L}$ of stabilizer rank $\le2$, so their spans are far from rank-attaining for them. The generic targets of S0381 are not $0/1$. So the whole goal route now runs through this question (and through the specific structure of $\mathbf 1_{\Lambda_k}$, round 29 route 07).

## Evidence

- `attacks/round29-depth/03-catch-up.md` Section 5, Question 5.1.

## History

- 2026-10-10 created in round 29 by route 03.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
