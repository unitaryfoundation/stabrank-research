---
id: S48174
aliases: [S48174]
kind: lemma
title: "A surviving wire forces independent faithful modules on the output pieces"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48097, S48098]
proofs: [attacks/auto-S46744-shared-label/REGISTERS.md, attacks/auto-S46744-shared-label/verify_registers.py]
referees: []
superseded_by:
tags: [tensor, degeneration, polynomial-multiplication]
statement_sha: 22ab062c89454eaa
---

## Statement

Suppose a complex tensor with an $s$-dimensional wire between $U,V$ degenerates to a sum of full rectangles sharing $U$ of dimension $sh$ and using independent spaces of sizes $p_i,q_i$ on $V,W$. Here $p_iq_i=sh$ and each piece identifies $U^*$ with the full matrix space. There is a limit $H\subseteq\operatorname{End}(U)$ of conjugates of $M_s\otimes I_h$ and faithful unital $H$-modules $D_i$ of dimensions $d_i\ge p_i$, with $\sum_i d_i\le\dim V$ for the original $V$ and $H$-linear surjections $D_i^{\oplus q_i}\to U$. For a restriction each $d_i$ is a multiple of $s$.

## Description

Omit the map on the wire leg V. The column space is invariant under the conjugated matrix algebra on U. After taking limits, generate a module from the columns of each piece.

## Evidence

REGISTERS.md, Section 2. Evaluation against the last leg of any full rectangle is onto the shared leg.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
