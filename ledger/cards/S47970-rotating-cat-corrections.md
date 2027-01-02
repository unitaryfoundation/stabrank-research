---
id: S47970
aliases: [S47970]
kind: theorem
title: "Eight sets and their rotations give exact T upper exponent below 0.3949505"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0002, S0007, S0300, S47968, S47969]
assumes: []
concludes: []
related: [S0006, S47967]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [T-state, cat, upper-bound, exact-rank]
statement_sha: 1bbbc83863a2238e
---

## Statement

The exact stabilizer rank of the 98-qubit magic cat is at most $259194796898$. Thus $c_T\le\log_2(259194796898)/96=0.39495047709865\ldots<0.3949505$.

## Description

Use the masked corrections of [[S47969]] on eight sets and their rotations by six, twelve and eighteen sites. Their net saving over [[S47968]] is 241,517,408 stabilizers. This reduces the term count by 1,381,966 compared with [[S47969]].

## Evidence

Section 11. The verifier checks the alternation, counts the cancelled words both directly and by inclusion–exclusion and verifies the final strict inequality with integer powers.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
