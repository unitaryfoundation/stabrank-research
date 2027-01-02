---
id: S48020
aliases: [S48020]
kind: theorem
title: "An upper bound on capture from the intersection dimension of a stabilizer with adaptive product axes"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S48018]
assumes: []
concludes: []
related: [S41673, S4550]
proofs: [attacks/auto-S41673-three-state-capture/GENERATORS.md, attacks/auto-S41673-three-state-capture/verify_generators.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, capture, restricted-model, lower-bound, NORM-BASED]
statement_sha: 5df32e67d46e2201
---

## Statement

Let $F=\cos^2(\pi/8)$, $C_*=16F^2-2$, $\eta=2/(6+C_*)$, $\rho=1-\eta/2$, $p_*=\log_F\rho$. For an unsigned stabilizer space $S$ and a string $b$ of single-site Pauli axes, let $B_b$ be the space of Paulis on those axes. Define
$$
 W_S(t)=\max \mathbb E_b t^{\dim(S\cap B_b)},
$$
over laws in a fixed qubit order with every conditional axis probability at least $\eta$. Any span $V$ of stabilizers with unsigned spaces $S_1,\ldots,S_k$ obeys
$$
 \|P_V T^{\otimes n}\|^{2p_*}\le\sum_i W_{S_i}(1/2).
$$

## Description

NORM-BASED. The cost $\rho^{-n} W_S(1/2)$ satisfies [[S48018]]. For a maximally mixed first qubit, projecting the other sites first shows that the three continuation values for the same fixed future axes are proportional to $1,1,1/2$. This guarantees the individual branch bound.

## Evidence

GENERATORS.md, Section 3.1. The verifier compares two recursions on every labeled graph state up to five qubits.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
