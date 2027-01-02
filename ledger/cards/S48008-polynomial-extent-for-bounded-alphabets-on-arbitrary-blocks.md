---
id: S48008
aliases: [S48008]
kind: theorem
title: "Polynomial extent for bounded alphabets on blocks of arbitrary size"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S2301, S48007]
assumes: []
concludes: []
related: [S4544, S42120, S44380, S44820]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [extent, rank-extent, block-product, product-states, NORM-BASED]
statement_sha: 6b89f90179f69096
---

## Statement

Suppose $k$ stabilizer products over one partition have at most $A\ge2$ distinct letters on each block. Every vector in their span satisfies
$$
 \xi(v)\le k^{1.566(A+1)}\|v\|^2.
$$
There is no bound on block size and the letters may be linearly dependent. For qubit products with at most two Pauli axes at each site the exponent can be taken to be $2.572$.

## Description

NORM-BASED. Replace the average over anticommuting axes of [[S48007]] by at most one axis per letter. The number of letters cannot grow when a local projection is applied to the whole list. For two Pauli axes, use the two signs of each and (13) with $D=1$. This improves the growth order of the general bounded-alphabet estimate in [[S4544]].

## Evidence

Section 6.3, with (13) verified for $D=1$ and the uniform estimate for all $D\ge2$.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
