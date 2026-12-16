---
id: S48103
aliases: [S48103]
kind: proposition
title: "The CONF target requires exponentially large average Schmidt rank"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48102]
assumes: []
concludes: []
related: [S43146, S48083, S48090]
proofs: [attacks/auto-S46744-shared-label/MIXED.md, attacks/auto-S46744-shared-label/verify_mixed.py]
referees: []
superseded_by:
tags: [tensor-rank, degeneration]
statement_sha: cfc7f34a9706a484
---

## Statement

For the matrix multiplication target in S43146 on $2P$ qubits, $m\le 2^{Q+37P/32}$ diagonal labels require average Schmidt rank at least $2^{27P/32}$ of the mapped labels across the two $P$-qubit registers in the specified target basis. The same lower bound applies to the operator Schmidt rank of the first map for product inputs.

## Description

The opposite orientation of the two first-register halves makes all the pairs cross. It gives a rank of $2^{2P+Q}$ before division by $m$.

## Evidence

Section 1 of MIXED.md, including the version on nearby cuts.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
