---
id: S48111
aliases: [S48111]
kind: theorem
title: "Small complementary ranks force an isomorphism to factor"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48102, S48110]
proofs: [attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/verify_fibers.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 8eaf1bd82448be02
---

## Statement

For an isomorphism $X\otimes Y\to B\otimes C$, let $r,s$ be its tensor ranks across the bipartitions $XB\mid YC$ and $XC\mid YB$, respectively. If $r\le\dim B$ and $s\le\dim C$, then equality holds in both and the map is a tensor product on $X,Y$ up to basis changes at $B,C$. In particular $\dim X$ is a square. If $r<\dim B$, then $s\ge\dim C+\lceil\dim C/(\dim X-1)\rceil$.

## Description

Evaluate the two contraction spaces at the same generic input. At least one evaluation is surjective. When both are isomorphisms, the evaluations at the other inputs act by intertwining operators. A simple quotient and Schur’s lemma give a common simple factor.

## Evidence

FIBERS.md, Section 2.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
