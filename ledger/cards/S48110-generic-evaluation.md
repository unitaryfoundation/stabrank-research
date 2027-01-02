---
id: S48110
aliases: [S48110]
kind: lemma
title: "An injective evaluation propagates to all larger mixed cuts"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48102, S48109]
proofs: [attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/verify_fibers.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 6756a309ea45ec9a
---

## Statement

Let $r_S$ be the flattening rank of a tensor across $BA_S$ and the remaining registers. For a qubit $i$ outside $S$, write $z=r_{S\cup\{i\}}$, $q=r_S$. The generic rank $a$ of evaluation at $i$ on the larger contraction space satisfies $3a\ge z+q$. If $q\ge2z-2$, then $r_{R\cup\{i\}}\le r_R$ for every $R\supseteq S$ omitting $i$.

## Description

Take two independent generic evaluations. The second sends the kernel of the first injectively into the intersection of the two images. An injective evaluation stays injective after adding factors and restricting to the corresponding contraction subspace.

## Evidence

FIBERS.md, Section 1.2, equations (5) and (6).

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
