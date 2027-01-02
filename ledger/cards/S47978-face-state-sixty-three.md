---
id: S47978
aliases: [S47978]
kind: theorem
title: "63 terms per sixteen extra face states, giving exact upper exponent log2(63)/16"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0001, S0300, S3600, S3611, S4315]
assumes: []
concludes: []
related: [S3613, S47976]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [face-centre, upper-bound, exponent, word-dictionary]
statement_sha: e22f700e019ce467
---

## Statement

For the face-state dictionary of [[S4315]], $R_{j+8}\le63R_j$ for all $j\ge1$. In particular $\chi(F^{\otimes(4+16l)})\le3\cdot63^l$ for $l\ge0$ and $c_F\le(\log_2 63)/16=0.37357999521874\ldots<3/8$. Here $F=(1+\sqrt3,1+i)$ as in [[S3611]].

## Description

Bevins's 24 words have three words ending in $a$, three in $b$ and two in $c$ in each first-letter group. His substitution grouped by the last letter has costs $6,9,9$ on $a,b,c$ respectively. Composing it with the first-letter substitution costs $3\cdot6+3\cdot9+2\cdot9=63$ instead of 64. The substitution applies to words in the dictionary, so the iteration uses $R_j$ throughout.

## Evidence

Section 16.1. The verifier regenerates Bevins's Table I from his 15-word identity, checks it, and verifies the maps and their composite over the ring $\mathbb Z[z]$ with $z^2=z-1$.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
