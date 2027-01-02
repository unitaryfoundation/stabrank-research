---
id: S48113
aliases: [S48113]
kind: proposition
title: "Four-qubit product columns give at most 16m/81 full pieces"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48102, S48112]
assumes: []
concludes: []
related: [S48106, S48107, S43105]
proofs: [attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/verify_fibers.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 5cf6ee7d78cf1f8b
---

## Statement

Take $m$ product columns on $n$ qubits in a diagonal configuration as in [[S48102]]. In a degeneration with product columns after the first map, a sum of $h$ full rectangular pieces with independent spaces on the last two registers has $h\le m(2/3)^n$ for $n\le4$. Each piece may use a separate arbitrary first-register identification. The same holds in all lengths when each identification factors into groups of at most four inputs up to separate changes at the last two registers.

## Description

Add the mixed ranks over the cuts and use [[S48112]]. If the first map converges to an invertible map it can instead be undone on the limit before testing the hypotheses. Unrestricted singular limits of the first map are outside this argument.

## Evidence

FIBERS.md, equation (2).

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
