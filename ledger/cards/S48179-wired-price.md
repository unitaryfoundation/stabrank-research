---
id: S48179
aliases: [S48179]
kind: proposition
title: "A single pencil enlarged by arbitrary wires cannot improve the full-piece certificate without a lossy degeneration"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48094, S48176, S48178]
assumes: []
concludes: []
related: [S48100]
proofs: [attacks/auto-S46744-shared-label/REGISTERS.md, attacks/auto-S46744-shared-label/verify_registers.py, attacks/auto-S46744-shared-label/PENCIL.md]
referees: []
superseded_by:
tags: [tensor, degeneration, polynomial-multiplication]
statement_sha: 8a1d519cbdff3778
---

## Statement

Let $d(A,B)=d(A,C)=u\ge t=d(B,C)>0$ at a complex spectral point satisfying the semidirect-sum inequality. For a $2\times b\times c$ pencil $P$, attach arbitrary matrix wires, absorbing any $BC$ wire into $P$ first. Restrict to independent full rectangular pieces on any one shared leg as in [[S48176]] and [[S48178]], or degenerate to them with all dimensions retained. Pricing the pieces separately by the semidirect-sum inequality and dividing out the added $AB,AC$ wires gives a lower estimate on $\phi(P)$ no greater than $2^u((b+c)/3)^t$. For $A$ shared this ceiling also holds in the dimension-loss cases of [[S48176]].

## Description

This rules out one approach to the strict pencil test at the Liu–Zhou point. A larger price for the unsplit tensor or a stronger bound on the entire semidirect sum remains possible.

## Evidence

REGISTERS.md, Section 1. The two matrix-leg cases use concavity with exponent t/u. PENCIL.md gives the link to the exact lower exponent.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
