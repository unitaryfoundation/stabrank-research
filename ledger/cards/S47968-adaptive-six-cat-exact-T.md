---
id: S47968
aliases: [S47968]
kind: theorem
title: "Conditioning on one bit gives exact T upper exponent below 0.394965"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007, S0300, S47967]
assumes: []
concludes: []
related: [S0006, S47963, S47964, S47965, S47966]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: c1ebc04a415378f9
---

## Statement

The magic cat on 98 qubits has complex stabilizer rank at most $R'=259436314306$. Therefore the exact T exponent ([[S0001]], [[S0300]]) satisfies
$$
 c_T\le\log_2(R')/96=0.39496447371978\ldots <0.394965 .
$$

## Description

On a path of 24 six-qubit cats, expand the correction of [[S47967]] from left to right. When the previous term fixes the incoming bit, the next tensor is a sum of two stabilizers on affine planes. One fixes the following bit too. This lowers the correction cost to 12,586,269,025 against 35,579,491,200 original words cancelled.

## Evidence

Section 9 of the proof. The verifier checks both conditional slices, their affine supports and fixed outputs, the recurrence by direct enumeration at short lengths, the zero count by two methods and the exponent bound with integers.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
