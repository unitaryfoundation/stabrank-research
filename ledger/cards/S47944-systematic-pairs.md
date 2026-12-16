---
id: S47944
aliases: [S47944]
kind: proposition
title: "A measured code can give a stronger bound than any triple subcode at the same directions"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47942, S47943]
assumes: []
concludes: []
related: [S47912, S47941]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/COLLISION.md, attacks/auto-S47922-two-sided/verify_collision.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, norm-based, partial-swap]
statement_sha: 977cb6eba5c8743e
---

## Statement

Let $r/k=8317/50000$, $G=[I_r\mid A\mid A]$ over the binary field with $(k-r)/2$ integral. There exist such matrices with effective dimension $r\log_2(3/2)$ for which [[S47942]] at the directions in COLLISION.md gives a T exponent above $0.00450248$ under [[S47912]]. Every subcode obeying the triple condition gives less than $0.00382768$ in the original formula at the same outer and triangle directions. These are bounds delivered by the formulas on this family, with no upper bound on the true exponent ([[S0001]], [[S0040]]).

## Description

NORM-BASED. The paired columns cancel in the cubic and the remaining columns are independent. Apply [[S47943]]. A triple subcode restricts to a self-orthogonal space on the systematic part. The expected weight polynomial of a uniform $A$ gives a strict swap test. The record in [[S47941]] uses a different family.

## Evidence

Section 6 of COLLISION.md. The verifier checks the strict margins by integer powering and the enumerator for 374 matrices. [[S47912]] is the same unchecked planar comparison as before.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
