---
id: S48124
aliases: [S48124]
kind: proposition
title: "The two-endpoint T bound gives a symmetric spanning exponent below 0.39513629"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47991, S47994, S48123]
assumes: []
concludes: []
related: [S47989, S47990]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_nested.py, attacks/auto-S47962-cat-contraction/verify_directions.py]
referees: []
superseded_by:
tags: [upper-bound, symmetric, stabilizer-rank]
statement_sha: 64869fdd2f22a868
---

## Statement

The exponent $c_{\rm sym}$ of the stabilizer spanning number of the symmetric subspace satisfies $c_{\rm sym}<0.39513629$. Thus a general single-qubit state costs at most $1.31506699$ under any admissible price from [[S47994]].

## Description

Apply the interpolation test in Section 22 to the T estimate in [[S48123]]. Use batches of 40408 qubits at T and 1072 at a face state. The sum of multiplicities as a fraction of the total degree is 1.000000116.

## Evidence

Section 29.1 checks the weighted sums over all 256 pivot lists by rational upper bounds. This step precedes the new mask calculation.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
