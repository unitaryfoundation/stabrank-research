---
id: S47962
aliases: [S47962]
kind: proposition
title: "A 110-qubit magic cat uses at most 7624915067835 stabilizers, saving 682417152 from the six-qubit tree"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007]
assumes: []
concludes: []
related: [S0006, S0014]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: 61f25f7bf2914da3
---

## Statement

For the magic cat of [[S0002]], the exact complex stabilizer rank ([[S0001]]) satisfies
$$
 \chi(\mathrm{cat}_{110})\le 3^{27}-682\,417\,152=7\,624\,915\,067\,835 .
$$

## Description

First contract five copies of [[S0007]] in a path. Attach one more six-qubit cat to each of its 22 exposed qubits. In the term where all five path factors are supported on the two constant strings, the same bit controls all 22 leaves. A five-cycle quadratic identity supplies a second expansion that preserves the relative phases on that bit. Subtracting it cancels 1,408,011,264 stabilizer terms at a cost of $2\cdot6^{11}$.

## Evidence

Sections 1–4 of the proof. The accompanying verifier groups the words by their letter counts in each half and checks the two coefficients of every group using integer arithmetic.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
