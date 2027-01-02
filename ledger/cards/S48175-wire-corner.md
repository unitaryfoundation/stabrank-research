---
id: S48175
aliases: [S48175]
kind: lemma
title: "A matrix algebra limit requires extra space on a rectangle wider than the wire"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48174]
assumes: []
concludes: []
related: [S48098]
proofs: [attacks/auto-S46744-shared-label/REGISTERS.md, attacks/auto-S46744-shared-label/verify_registers.py]
referees: []
superseded_by:
tags: [tensor, degeneration, polynomial-multiplication]
statement_sha: 0715fd006aa16464
---

## Statement

In [[S48174]] we have $d_i\ge s$. If $p_i>s$, then
$$d_i\ge f(s)=\left\lceil(3+\sqrt{8s(s-1)+1})/2\right\rceil>\sqrt2\,s.$$

## Description

A primitive idempotent of rank hk on the shared space cuts out a corner of dimension k squared. The trace-zero part is an algebra of nilpotents of index at most k. A triangular degeneration bounds its dimension by counting edges between k groups.

## Evidence

REGISTERS.md, Section 3. The integer verifier compares the formula with a minimization over all primitive rank partitions through 200.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
