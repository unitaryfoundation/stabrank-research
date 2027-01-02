---
id: S48013
aliases: [S48013]
kind: lemma
title: "Two arbitrary stabilizers on a block admit a rank-one matrix representation with a contractive T functional"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S4550, S41819]
assumes: []
concludes: []
related: [S42043, S42044, S41673]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: acc86ff92e4dd29b
---

## Statement

For any two unit stabilizers $s_0,s_1$ on $m$ qubits, take phases giving $g=\langle s_0|s_1\rangle\ge0$, let $F=\cos^2(\pi/8)$ and $a_i=F^{-m/2}\langle T^{\otimes m}|s_i\rangle$. Then
$$
 |g-\bar a_0a_1|\le1-g+\sqrt{(1-|a_0|^2)(1-|a_1|^2)}.
$$
There is a Frobenius isometry $A$ on their span taking both to rank-one matrices and a matrix $C$ of operator norm at most one such that $\operatorname{Tr}(C^* A(s_i))=a_i$.

## Description

NORM-BASED. For a fidelity maximizer use pivot coordinates on the support of the second state. Otherwise the gap in [[S41819]] and the stabilizer-code estimate in [[S4550]] suffice. Map both states to projectors with the same Gram matrix, compute the trace norm of every linear combination and extend the linear functional by Hahn–Banach.

## Evidence

Sections 8.1 and 8.2, especially (18). The verifier checks all three small code dimensions by rational inequalities.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
