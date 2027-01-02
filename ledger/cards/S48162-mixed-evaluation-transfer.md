---
id: S48162
aliases: [S48162]
kind: lemma
title: "A missing evaluation direction forces a missing dimension at every larger cut"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48110]
assumes: []
concludes: []
related: [S48112]
proofs: [attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/verify_transfer.py, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/verify_fibers.py, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 7618c79323249130
---

## Statement

For an isomorphism from qubits to two outputs let $r_S$ be the mixed rank from [[S48110]], and let $a_S$ be the generic evaluation rank from $W_{Si}$ to $W_S$ at a site $i$ outside $R$, with $S$ contained in $R$. Put $d=2^{|R|-|S|}$. Then $r_R-a_R\ge\lceil(r_S-a_S)/d\rceil$ and $r_{Ri}-a_R\le d(r_{Si}-a_S)$.

## Description

Project the known support on the small cut modulo the image of the evaluation. Even though the evaluated larger support vanishes there, all contractions of the unevaluated larger support must still span the quotient.

## Evidence

Section 1 of TRANSFER.md proves both estimates. The verifier checks 17,784 extensions of cuts of 96 integer maps.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
