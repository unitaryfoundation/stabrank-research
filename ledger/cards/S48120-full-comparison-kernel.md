---
id: S48120
aliases: [S48120]
kind: theorem
title: "A full comparison kernel forces a Pauli configuration on the logical inputs"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S0001, S48117, S48118]
assumes: []
concludes: []
related: [S46740, S48115]
proofs: [attacks/auto-S46744-shared-label/JOINT.md, attacks/auto-S46744-shared-label/verify_joint.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 5fb59dee09771875
---

## Statement

Use the notation of [[S48117]] and [[S48118]] with $k>0$. If $r_A=2k$, the isometry on the logical inputs, up to fixed stabilizer factors, a logical input Clifford and invertible local output maps, has the form
$$\psi\longmapsto\sum_{y\in\mathbb F_2^{2k-w_A}}P_y\psi\otimes |y\rangle_B|y\rangle_C$$
for Paulis $P_y$ at $A$. The same holds with the sites permuted.

## Description

Pair the checks on each edge at one of its ends. The radical dimension on BC is the kernel dimension at A minus the dimension of local logical operators there, plus the number of common bits. After fixed Bell pairs are removed, the common labels exhaust B and C. Conditional Choi vectors differ by Paulis.

## Evidence

JOINT.md, Section 5. The verifier checks the edge dimensions before and after accounting for fixed Bell pairs and common bits.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
