---
id: S48178
aliases: [S48178]
kind: theorem
title: "Rectangles sharing a matrix leg of a pencil with extra wires"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48174, S48175, S48177]
assumes: []
concludes: []
related: [S48176, S48097]
proofs: [attacks/auto-S46744-shared-label/REGISTERS.md, attacks/auto-S46744-shared-label/verify_registers.py]
referees: []
superseded_by:
tags: [tensor, degeneration, polynomial-multiplication]
statement_sha: a755feea1938a7b3
---

## Statement

With $S$ as in [[S48176]], suppose the full rectangles instead share $B$, using independent spaces on $A,C$ and an arbitrary isomorphism of the entire $bs$-dimensional $B$ space in each piece. Then $3N\le 2r(1+c/b)$ for any restriction and for any degeneration using all dimensions on $A,C$. If $C$ is shared instead, $3N\le 2s(1+b/c)$.

## Description

Two unequal full pieces may have nonzero intertwiners. Stacking the intertwiners bounds the dimension of their space by the ratio of the row counts. The algebra from the remaining wire has a block triangular form, and its diagonal image satisfies the half-dimension lemma in the relevant case.

## Evidence

REGISTERS.md, Sections 2 and 5. The verifier solves equation (8) for 32,409 pairs with relative permutation identifications through shared dimension seven. It also checks 216 rectangular examples that attain the bound.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
