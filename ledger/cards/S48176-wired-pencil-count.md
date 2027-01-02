---
id: S48176
aliases: [S48176]
kind: theorem
title: "Dimension bounds for full pieces sharing the two-slice leg of a pencil with two extra wires"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48174, S48175]
assumes: []
concludes: []
related: [S48094, S48100]
proofs: [attacks/auto-S46744-shared-label/REGISTERS.md, attacks/auto-S46744-shared-label/verify_registers.py]
referees: []
superseded_by:
tags: [tensor, degeneration, polynomial-multiplication]
statement_sha: d63bb0843ce624c8
---

## Statement

For a complex $2\times b\times c$ tensor $P$ set $S=P\otimes E_{AB}(s)\otimes E_{AC}(r)$. If $S$ restricts to $N$ full rectangles sharing $A$ with independent $B,C$ spaces, each using a basis of the $2sr$-dimensional shared space, then $3N\le b+c$. For a degeneration using all dimensions, each rectangle has shape $(s,2r)$ or $(2s,r)$. Even with dimensions discarded on $B,C$, the same count bound holds for degenerations when $\min(b,c)\le9$, $sr<150$, or $f(s)/s+f(r)/r\ge3$ with $f$ from [[S48175]].

## Description

Apply the wire lemma separately on the two independent legs. With exact maps the two costs per rectangle are integers of product at least two. For limits of maps use the two corner estimates instead.

## Evidence

REGISTERS.md, Sections 2 and 4. At wire sizes 10 and 15 the estimate alone allows a cost below three. There is no claimed construction at these sizes.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
