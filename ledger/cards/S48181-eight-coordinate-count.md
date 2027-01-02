---
id: S48181
aliases: [S48181]
kind: proposition
title: "Full rectangles on eight coordinates require border rank at least ten thirds of their count"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48180]
assumes: []
concludes: []
related: [S48091, S48092]
proofs: [attacks/auto-S46744-shared-label/RECTANGLES.md, attacks/auto-S46744-shared-label/verify_rectangles.py, attacks/auto-S46744-shared-label/audit_rectangles.py, attacks/auto-S46744-shared-label/SMALL.md, attacks/auto-S46744-shared-label/ASYMMETRIC.md]
referees: []
superseded_by:
tags: [tensor, matrix-multiplication, degeneration, lower-bound]
statement_sha: b754aa441c96f743
---

## Statement

An arbitrary sum of $N$ full rectangular pieces with first dimension eight, split at both other legs as in [[S48180]], has border rank at least $10N/3$. Both orientations of the two shapes may occur.

## Description

Take five ninths of the average ordinary flattening bound and four ninths of the averaged bounds from the two exterior matrices with parameters (2,4) and (4,2).

## Evidence

RECTANGLES.md, Section 2. No product assumption or spectral input is used.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
