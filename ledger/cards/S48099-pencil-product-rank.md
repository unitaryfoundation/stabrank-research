---
id: S48099
aliases: [S48099]
kind: theorem
title: "Koszul rank formula for the product of two matrix pencils"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48094, S48095, S48098]
proofs: [attacks/auto-S46744-shared-label/PRODUCTS.md, attacks/auto-S46744-shared-label/verify_products.py]
referees: []
superseded_by:
tags: [tensor-rank, degeneration, matrix-pencil]
statement_sha: db6fbd3c0f65fae2
---

## Statement

Let $X,Y$ be matrix pencils of formats $(2,b,c)$ and $(2,d,e)$, compressed on the last two legs. A generic projection of the first space of their product to dimension three gives Koszul rank $3bd-(2b-c)(2d-e)$.

## Description

Change the two pencil bases so the projection kernel is the alternating line. The Koszul kernel then identifies with the product of the two spaces of relations $X_1x_0=X_0x_1$ and $Y_1y_0=Y_0y_1$. The inverse uses injectivity of both pairs of stacked slices.

## Evidence

Section 1 of PRODUCTS.md gives the isomorphism. The verifier computes 1,352 projected ranks including mixed regular and singular pencils.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
