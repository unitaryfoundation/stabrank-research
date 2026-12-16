---
id: S48097
aliases: [S48097]
kind: lemma
title: "The dimension of commuting input and output map pairs multiplies on concise tensors"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S0001]
assumes: []
concludes: []
related: [S48096, S46744]
proofs: [attacks/auto-S46744-shared-label/PENCIL.md, attacks/auto-S46744-shared-label/verify_pencil.py]
referees: []
superseded_by:
tags: [tensor, degeneration, invariant]
statement_sha: 0fd0040efd4f9599
---

## Statement

For $R:A\times B\to C$ let $e(R)$ be the dimension of the space of pairs $(U,V)$ with $R(a,Ub)=V R(a,b)$ for every $a,b$. With the last two dimensions unchanged this cannot decrease in a degeneration. For tensors of full flattening rank on these two legs it multiplies under tensor product.

## Description

Closedness follows from the minors of a matrix linear in the coefficients. Under the two rank assumptions the pair space identifies with the intersection of two images, and this intersection commutes with tensor product.

## Evidence

Section 4.2 of PENCIL.md. The elementary linear-algebra argument uses no spectral input.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
