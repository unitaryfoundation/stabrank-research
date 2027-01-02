---
id: S48095
aliases: [S48095]
kind: proposition
title: "The exact T lower exponent at the Liu-Zhou point improves precisely above the linear polynomial multiplication threshold"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S43103, S48085, S48087, S48094]
assumes: []
concludes: []
related: [S43105, S43146]
proofs: [attacks/auto-S46744-shared-label/PENCIL.md, attacks/auto-S46744-shared-label/verify_pencil.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: 6132fa7b7534eb0d
---

## Statement

Use the spectral point of [[S48087]] with $a=\log_2(4/3)$, $t=1-1/(16a^2)$ and $u=v=1/2+1/(8a)$. The full-orbit exponent at that point is greater than $a-1/2+1/(16a)$ iff $\log_2\phi(P_2)>u+t\log_2(5/3)=1.2707486468\ldots$ with $P_2$ from [[S48094]]. A lower bound $\log_2\phi(P_2)\ge1.278$ would give exponent greater than $0.07016509$.

## Description

Substitute the symmetric wire prices in the two pencil cuts of [[S48094]] and use the full-orbit ratio of [[S48085]]. The same rectangular inputs as for [[S48087]] select the point. The strict comparison remains open.

## Evidence

PENCIL.md Section 2 gives the reduction. The verifier encloses all thresholds by rational intervals.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
