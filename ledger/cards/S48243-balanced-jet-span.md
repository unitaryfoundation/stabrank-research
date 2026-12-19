---
id: S48243
aliases: [S48243]
kind: lemma
title: "Balanced Taylor coefficients at any two disjoint finite sets of qubit rays"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0300]
assumes: []
concludes: []
related: []
proofs: [attacks/auto-S48242-recursive-qubits/README.md]
referees: []
superseded_by:
tags: [spanning, interpolation, symmetric-subspace]
statement_sha: 3f79d96303cb9f98
---

## Statement

Let two disjoint sets of qubit rays have positive sizes $p,f$, put $`g=\gcd(p,f)`$ and $s=(p+f)/g$. Take $s$ registers of $gU$ qubits for any integer $`U\ge1`$. Use the $s$ cyclic shifts of a pattern with $p/g$ consecutive registers of the first type and $f/g$ of the second. Take every tuple of rays of the specified types. The Taylor coefficients of total order at most $U$ of the product of the register powers, in independent local coordinates at those tuples, span the tensor product of the symmetric subspaces of the registers.

## Description

The balancing construction in Appendix B of Tang et al. admits a proof by multiplying over the inverse images in each register. For six Pauli rays and eight face rays the width is 14U and the required order is U.

## Evidence

Section 2. The polynomial degree bound and order of vanishing are exact.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
