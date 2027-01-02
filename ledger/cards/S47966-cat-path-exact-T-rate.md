---
id: S47966
aliases: [S47966]
kind: theorem
title: "A path of six-qubit cats gives exact T upper exponent below 0.39596"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007, S0300, S47964]
assumes: []
concludes: []
related: [S0006, S47962, S47963, S47965, S43105]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: 43617b40dc466a1e
---

## Statement

Let $\lambda=996115/10^6$. For all positive integers $M$, the magic cat on $20M+2$ qubits has complex stabilizer rank at most $O((3^5\lambda)^M)$ with an absolute implied constant. The exact T exponent ([[S0001]], [[S0300]]) therefore satisfies
$$
 c_T\le\frac{\log_2(3^5\lambda)}{20}
 =0.39595983588152\ldots <0.39596.
$$

## Description

Attach four leaves to each center of a path of six-qubit magic cats. In the three-term expansion of the centers ([[S0007]]), consecutive copies of the GHZ term have one common bit. Generalize the calculation of [[S47964]] to unequal group sizes, use a constant term in the phase table and pair runs of two and three centers. Summing the resulting bounds over all words reduces to two scalar recurrences. The result improves [[S47965]].

## Evidence

Section 7 of the proof. The verifier computes the cancellation counts by two methods, then checks the cost factors, both geometric tails and the exponent comparison exactly.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
