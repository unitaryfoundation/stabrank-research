---
id: S48183
aliases: [S48183]
kind: proposition
title: "One or two CCZ states at four T states each cannot beat Liu-Zhou by the separate rectangle prices"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S43147, S48182]
assumes: []
concludes: []
related: [S43105, S48084, S48093]
proofs: [attacks/auto-S46744-shared-label/RECTANGLES.md, attacks/auto-S46744-shared-label/verify_rectangles.py, attacks/auto-S46744-shared-label/audit_rectangles.py, attacks/auto-S46744-shared-label/SMALL.md, attacks/auto-S46744-shared-label/ASYMMETRIC.md]
referees: []
superseded_by:
tags: [tensor, matrix-multiplication, degeneration, lower-bound, T-state]
statement_sha: 54985dd70dca56ae
---

## Statement

Under the assumption of [[S48182]], prepare one or two CCZ states with four T states per CCZ. Use a Pauli configuration of the resulting block, the uniform stabilizer bound and the semidirect-sum estimate from pricing rectangular pieces separately. The exponent certified per T is at most 0.052097612 for one CCZ and 0.064778423 for two, even allowing all shapes with independent output spaces and all wire prices.

## Description

One CCZ uses the entry at three qubits and two use the entry at six qubits. The cost convention matters. No statement about a cheaper preparation or the unsplit spectral value follows.

## Evidence

RECTANGLES.md, Section 1. The check includes the parity projection and phase identity for the four-T preparation.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
