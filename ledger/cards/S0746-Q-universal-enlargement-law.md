---
id: S0746
aliases: [S0746]
kind: question
title: Q - universal enlargement law - does every stabilizer span of dimension M on n qubits enlarge to dimension (nM)^C with relative depth <= n^(1-delta)?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0741]
related: [S0392, S0426, S0381, S0743, S0745, S0747, S0562]
proofs: []
referees: [attacks/round29-depth/10-referee-07.md]
superseded_by:
tags: [question, exchange, relaxed, lattice]
statement_sha: 9c81b41a22859920
---

## Statement

Are there $C\ge1$ and $\delta>0$ such that for every $n$, every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ of dimension $M$ and every $t\in L_V$, there is a stabilizer-spanned $V'\ni t$ with $\dim V'\le(nM)^C$ and $e^{\min}(V',t)\le n^{1-\delta}$? Equivalently, up to changing $C$ (by [[S0743]](1), summing over an $R$-basis of $L_V$): does every such $V$ lie in a stabilizer-spanned $V'$ of dimension $\le(nM)^{C}$ in which the relative exponent of $V$ ([[S0741]]) is $\le n^{1-\delta}$?

## Description

The enlargement form of round 29's universal law. The universal law itself ("spans of dimension $n^{O(1)}$ on $n$ qubits have $a_{\max}\le n^{1-\delta}$", route 01 dichotomy) is the case $V'=V$, so it implies this one. A positive answer implies the goal through [[S0747]] and [[S0744]].

Status of the evidence: every known deep family is shallow after polynomial enlargement ([[S0743]]). Tensor towers live on $O(\log M)$ qubits. Sign-chain targets have depth $\le2$ at dimension $M^2/2$ for any number of levels. Whether the **whole** lattice $L_V$ of a sign chain enlarges shallowly is open. A counterexample must be a polynomial-dimensional span on $n$ qubits that keeps depth $n^{1-o(1)}$ in every polynomially larger span. If the goal fails at every fixed layer, then for every $(C,\delta)$ the rank-attaining spans of the layers $\mathbf 1_{\Lambda_k}$ with $k>4C/\delta$ give such counterexamples (route 07 Cor 0.6). So a positive answer contains the goal, and a counterexample need not come from anywhere else.

## Evidence

`attacks/round29-depth/07-target-lever.md` Question 0.7(a), Corollary 0.6.

## History

- 2026-10-10 created in round 29 route 07.
- 2026-10-10 refereed by round 29 route 10 (fixes applied before first build): no change needed (the "equivalently" clause holds with $C\to C+2$; route 07 Cor 0.6 is valid for $k>(3+2\epsilon)C$, which $k>4C/\delta$ provides).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
