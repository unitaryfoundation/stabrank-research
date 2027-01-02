---
id: S48400
aliases: [S48400]
kind: theorem
title: Every unit vector of stabilizer rank at most three has second Renyi moment at least 1/180
status: refereed
priority: normal
date: 2027-01-01
round: attacks/auto-S43108-rank-three-floor
uses: [S0001, S3780, S41400, S44140]
assumes: []
concludes: []
related: [S43108, S43109, S46863, S46864]
proofs: [attacks/auto-S43108-rank-three-floor/README.md#01-proof]
referees: [attacks/auto-S43108-rank-three-floor/referees.md#01-referee-s48400]
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, stabilizer-codes, NORM-BASED]
lean:
statement_sha: 8e4e09b71a7449c9
---

## Statement

For every integer $n\ge1$ and every unit vector $f\in(\mathbb C^2)^{\otimes n}$
with stabilizer rank $\chi(f)\le3$ as in [[S0001]], the second stabilizer
Renyi moment of [[S41400]] satisfies
$$\Psi_2(f)\ge\frac1{180}>3^{-5}.$$

## Description

This covers the remaining eight to eleven effective qubits of [[S46864]].
The full code bound covers a common code of dimension at most 256.
Otherwise, either the three lines have small pairwise overlaps, or two
of them lie in a code of dimension at most 16 whose projector has small
overlap with the third line. In the latter case one of two projection
probabilities must be large. Applying the code floor after projection
retains a fourth power of that probability.

This proves the rank-three case of [[S43108]] with constant one.
The unrestricted hypothesis of [[S43109]] is still open.

## Evidence

Analytic proof in `attacks/auto-S43108-rank-three-floor/README.md#01-proof`.
No numerical search over coefficients is required.

## History

- 2027-01-01 Proof supplied for the rank-three case of S43108.
- 2027-01-01 An independent fresh-context referee returned Correct. No changes were required. Status set to refereed.
