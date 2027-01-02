---
id: S48185
aliases: [S48185]
kind: theorem
title: "The sum of mixed ranks of a unitary with one binary output is at least three to the n"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S46744-shared-label
uses: [S48184]
assumes: []
concludes: []
related: [S48172, S48105]
proofs: [attacks/auto-S46744-shared-label/UNITARY.md, attacks/auto-S46744-shared-label/verify_unitary.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 5e78f92cf5727ea4
---

## Statement

For a unitary on $n$ qubits with output dimensions $2$ and $2^{n-1}$, write $r_S$ for its rank with the binary output and inputs in $S$ against the other legs. Conjugate the three Pauli operators at the binary output back to the inputs. If $m$ is their total squared coefficient mass on Pauli strings of weight at least three in normalized Hilbert-Schmidt norm, then $\sum_S r_S\ge 3^n(1+m/54)$. The sum is $3^n$ exactly when a single input goes to the binary output by a one-qubit unitary independently of all remaining inputs.

## Description

Averaging the single-cut inequality over subsets of density two thirds gives the rank bound. Equality forces all nonzero Pauli strings to have the same support. The commutator excludes common support of size two.

## Evidence

UNITARY.md, Section 4. The verifier checks equality on all permutations through three inputs and a sample through seven inputs.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
