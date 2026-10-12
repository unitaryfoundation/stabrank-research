---
id: S0407
aliases: [S0407]
kind: question
title: does some minimal-depth rank-attaining decomposition of the layer have a non-trivially Pauli-invariant deep sub-web?
status: stated
priority: parked
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0004, S0041, S0100]
related: [S0209, S0402, S0400, S0205, S0203, S0316]
proofs: []
referees: []
superseded_by:
tags: [exact, Dicke, projection, exchange, open]
statement_sha: 5894fa5332533088
---

## Statement

For all large $n$ with $e^{\min}(\mathbf 1_{\Lambda_5})>0$: is there a rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ of depth $e^{\min}(\mathbf 1_{\Lambda_5})$ containing a sub-web $W$ with $|W|\ge2$ and a piece of minimal valuation, together with a Hermitian Pauli $P$ such that $PV_W=V_W$ but $P$ is not, up to sign, in the stabilizer group of every piece of $W$?

## Description

Route 03 of round 26, Question 4.5: the target-relative, non-trivial form of [[S0209]]. The literal S0209 holds trivially for the layer ($Z^{\otimes n}$, [[S0400]]) and fails for general integral targets ([[S0402]]). By round 26 route 02 Thm 1.2 every span is the unique optimal span of some integral target, so an answer must use the layer's own structure: its symmetries ([[S0316]]), the permutation action, the layer. Even a positive answer only allows the eigen-exchange of [[S0203]], which changes depth by at most 2 in either direction; the depth-relevant refinement asks that this exchange lower the depth ([[S0205]]: the smallest-support axis of a logical qubit is never deeper).

## Evidence

`attacks/round26-towers/03-invariant-subwebs.md` §4, Question 4.5.

## History

- 2026-10-05 created in round 26 by route 03.
- 2026-10-12 parked by the coordinator (ledger review): the invariant-sub-web route gave only negative results at the layer ([[S0400]], [[S0406]]) and no open card depends on this question.
