---
id: S48022
aliases: [S48022]
kind: theorem
title: "Unconditional exponential approximate rank for lists with many bounded-weight stabilizer generators"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040, S48020, S48021]
assumes: []
concludes: []
related: [S41673, S43861, S48019]
proofs: [attacks/auto-S41673-three-state-capture/GENERATORS.md, attacks/auto-S41673-three-state-capture/verify_generators.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, capture, restricted-model, lower-bound, NORM-BASED]
statement_sha: 5acd6e80b500c5ad
---

## Statement

Suppose each of $k$ stabilizers spanning $V$ on $n$ qubits has at least $l$ independent checks of Pauli weight at most $w$. With $p_*$ of [[S48020]] and $r_w>0$ of [[S48021]],
$$
 \|P_V T^{\otimes n}\|^{2p_*}\le k 2^{-l r_w}.
$$
For $l\ge\gamma n$ with $\gamma>0$ and fixed $w$, this gives a polynomial amplification bound $F^n k^{\log_2(1/F)/(\gamma r_w)}$ on the squared capture. It also gives $k\ge(1-\delta^2)^{p_*}2^{\gamma n r_w}$ at Euclidean error $\delta<1$.

## Description

NORM-BASED. There is no bound on the number of generators touching a qubit. All supports, axes and entanglement patterns may vary across terms. As an example, the terms may use arbitrary depth-$d$ circuits of disjoint two-qubit Clifford gates per layer with arbitrary one-qubit Cliffords, starting from products of stabilizers. Take $\gamma=1,w=2^d$.

## Evidence

GENERATORS.md, Section 3.3, equation (9), and the certified table for $w=1,\ldots,6$.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
