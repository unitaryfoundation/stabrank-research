---
id: S48171
aliases: [S48171]
kind: lemma
title: "A binary kernel projected onto triples gives ten simultaneous bounds"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48110]
assumes: []
concludes: []
related: [S48162]
proofs: [attacks/auto-S46744-shared-label/SIX-BINARY.md, attacks/auto-S46744-shared-label/verify_six_binary.py, attacks/auto-S46744-shared-label/audit_six_binary.cpp, attacks/auto-S46744-shared-label/FIVE-INPUTS.md, attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 3e1e22d0eef8eac2
---

## Statement

For an isomorphism from six qubits to outputs of dimensions 2 and 32, let $m$ be the kernel dimension of a generic evaluation at $i$ on the full support $W_F$ of [[S48110]]. Let $k_T$ be the kernel dimension on $W_{T\cup\{i\}}$ for triples $T$ omitting $i$. For $m=10,\ldots,15$, respectively, the sum of $\min(m,k_T)$ over all ten triples is at least $47,50,51,54,55,56$.

## Description

Retain the output bit in every projection. Split an echelon pivot set first by that bit and then by a remaining input bit. The bound counts distinct projected leading words.

## Evidence

Section 4 of SIX-BINARY.md. The main checker uses a recursion. The second calculation enumerates coordinate downsets of the five-cube.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
