---
id: S48090
aliases: [S48090]
kind: proposition
title: "CONF has no witness through twelve qubits by the square Koszul bound"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S43146, S43147, S48089]
proofs: [attacks/auto-S46744-shared-label/SMALL.md, attacks/auto-S46744-shared-label/verify_small.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: 7202ff8dfb69a724
---

## Statement

Every degeneration from a configuration with $k$ labels to the sum along $A$ of $2^Q$ pieces $E_{AB}(p)\otimes E_{AC}(p)$ with $p=2^P$ requires $k\ge(2p-1)2^Q$, even with different bases at $A$. Consequently [[S43146]] has no witness for $1\le P\le6$.

## Description

Apply the square Landsberg–Ottaviani bound with one projection generic for all pieces. A projection sending $a_{ij}$ to $e_{i+j}$ suffices on a single piece by Vandermonde inversion. The comparison with the required number of labels reverses at $P=7$.

## Evidence

SMALL.md Section 1 and verify_small.py. The square bound is Landsberg and Ottaviani, arXiv:1112.6007, Corollary 1.2.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
