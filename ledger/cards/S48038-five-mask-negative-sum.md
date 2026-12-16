---
id: S48038
aliases: [S48038]
kind: proposition
title: "Counting negative contributions with five masks above four sites per dimension"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48036, S48030]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/FIVE.md, attacks/auto-S41673-three-state-capture/verify_five.py, attacks/auto-S41673-three-state-capture/five.cpp]
referees: []
superseded_by:
tags: [T-state, capture, stabilizer-codes]
statement_sha: 0448cfe92ee64f9c
---

## Statement

Assume the same quotient hypotheses as [[S48037]] except that $\lambda=m/k>4$. For the retained set $D$ chosen using the greedy order there is a strict upper bound of one on $\sum_{g\text{ active},g\ne0} x_g 2^{-w_g/2}(1+\alpha|\pi(g)\cap D|/|D|)$, where $\alpha=0$ through $\lambda=1/(-\log_2 F)$ and $0.641$ above it.

## Description

Bound the layers by pairing with the lightest active mask. On the remaining lists use constraints on triples of signs and on intersections of shortened kernels. The final cases each have four deleted sites.

## Evidence

FIVE.md, Sections 3–4 and five.cpp. The integer verifier checks both constants and the tail after threshold 30.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
