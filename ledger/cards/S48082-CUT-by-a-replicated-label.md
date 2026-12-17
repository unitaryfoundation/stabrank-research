---
id: S48082
aliases: [S48082]
kind: theorem
title: "CUT holds for every Pauli subset by adding one shared register"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S46744-shared-label
uses: [S41561, S43100, S44023, S46740]
assumes: []
concludes: []
related: [S46741, S46744, S43146]
proofs: [attacks/auto-S46744-shared-label/README.md, attacks/auto-S46744-shared-label/verify.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor]
statement_sha: c7d250ef2e3e1ba3
---

## Statement

For $b\ge1$, every nonempty $S\subseteq G=\mathbb Z_4^b$ and every spectral point $\phi$ on $A,B,C$, with $t=d_\phi(B,C)$, the configuration of [[S44023]] satisfies
$$\phi(\Theta_S)\le\phi(L_T)^b(|S|/4^b)^t.$$
This proves the statement of [[S46744]]. The same inequality holds for a multiset with a separate label for each occurrence.

## Description

In $\Theta_G\otimes E_{BC}(|S|)$, partition $(g,s)$ by $g-s$. The blocks are disjoint on both label spaces. All $4^b$ blocks are locally isomorphic to $\Theta_S$ by translation at $A$, so [[S43100]] gives the bound. At $t=0$ one block is a restriction. This removes the defect in [[S46741]] even when all translates intersect.

## Evidence

See the proof in Section 1. The verifier checks the two copies of each label and the column phases on 2,537 examples.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
