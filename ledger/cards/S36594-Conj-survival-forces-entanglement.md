---
id: S36594
aliases: [S36594]
kind: conjecture
title: Conj SE - a stabilizer state with u free coordinates that survives every deep product bra without <1| with probability at least 2^(-kappa) has Schmidt exponent at least c u/(kappa+1) - O(1) across some cut
status: stated
priority: parked
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001]
assumes: []
concludes: []
related: [S36590, S36593, S35822]
proofs: []
referees: []
superseded_by:
tags: [second-layer, survival-count, entanglement, open, round55]
lean:
statement_sha: 13a3733ef33949aa
---

## Statement

For $X\subseteq[n]$ let $\mu_X$ be the uniform law on product bras $\bigotimes_{x\in X}\langle b_x|$ with $b_x\in\{\langle0|,\langle+|,\langle-|,\langle+i|,\langle-i|\}$. There is $c>0$ such that: if a stabilizer state $s$ on $n$ qubits has a set $U$ of $u$ coordinates onto which its support flat projects surjectively, and $\Pr_{\mu_X}[\langle b|_Xs\ne0]\ge2^{-\kappa}$ for every $X\subseteq[n]$, then $s$ has Schmidt exponent at least $cu/(\kappa+1)-O(1)$ across some bipartition.

## Description

Checked: $|+\rangle^{\otimes u}$ survives $\mu_U$ with probability $(4/5)^u$; the $X$- and $Y$-basis GHZ states $\mathbf 1_{\mathrm{Odd}}$, $S^{\otimes u}\mathbf 1_{\mathrm{Odd}}$ with probability $\le2(4/5)^u$; a uniform random stabilizer state survives every nonzero stabilizer map with probability $>0.419$ ([[S36590]]) and is near-maximally entangled. Bras in $\mu_X$ never kill $W_A\otimes W_B$. SE is the intended input to [[S36593]]: survival forces entanglement, while the per-map Kraft dichotomy needs survivors of low exponent at every cut. No bound is derived from SE yet.

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Section 1.4.

## History

- 2026-11-22 created in round 55 by line 04.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
