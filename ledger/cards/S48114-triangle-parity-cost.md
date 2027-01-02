---
id: S48114
aliases: [S48114]
kind: lemma
title: "The triangle parity map sends a stabilizer to Bell triangles and four-level GHZ states"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S0001, S41561]
assumes: []
concludes: []
related: [S41567, S48084]
proofs: [attacks/auto-S46744-shared-label/LIFTS.md, attacks/auto-S46744-shared-label/verify_lifts.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: ed1f51b09aabb1cd
---

## Statement

For a one-qubit vector $w$ set $W(w)=\sum_{x,y,z}w_{x+y+z}|x,y\rangle_A|x,z\rangle_B|y,z\rangle_C$ with indices in the binary field. If an $n$-qubit stabilizer has affine support of dimension $d$, its image under the tensor power of $W$ is locally Clifford equivalent up to scale to $d$ Bell triangles and $n-d$ four-level GHZ states. At any tripartite spectral point with sum $s$ of the three wire distances, the largest log-base-two value on these images is $n\max(2,s)$.

## Description

Each pair of edge labels meets at one party. This makes every quadratic phase locally removable. All three edges can then use the same linear change of basis.

## Evidence

Sections 1 and 2 of LIFTS.md. The verifier enumerates all stabilizer rays through three qubits and checks the local phases, support coordinates and Pauli multiplicities.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
