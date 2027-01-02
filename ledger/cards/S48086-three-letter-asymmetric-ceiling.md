---
id: S48086
aliases: [S48086]
kind: proposition
title: "Keeping asymmetric wire prices in the Liu-Zhou split cannot raise its exponent under the AVZ upper bound"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S46744-shared-label
uses: [S41561, S43100, S43102]
assumes: []
concludes: []
related: [S43101, S43103, S43104, S43105]
proofs: [attacks/auto-S46744-shared-label/README.md, attacks/auto-S46744-shared-label/verify.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: 22cb51952ab433d0
---

## Statement

Assume the upper bound in Amanov, van den Berg and Zuiddam, arXiv:2610.30054, Theorem 1.2, over $\mathbb C$. Put $u=d_\phi(A,C), v=d_\phi(A,B), t=d_\phi(B,C)$ and $a=\log_2(4/3)$. Then at every spectral point
$$t\log_2(2^{u/t}+2^{v/t})-1-t\log_2(3/2)\le a-1/2+1/(16a),$$
where the first term at $t=0$ means $\max(u,v)$.

## Description

The left side is the exponent from [[S43102]] before the arithmetic-geometric mean estimate. The entropy formula for log-sum-exp reduces the question to the rectangle $(p,1-p,s)$ with $s=h_2(p)-\log_2(3/2)$. One has $s\le\min(p,1-p)$ and $s\le4ap(1-p)$. The rectangular upper bound gives the result. Sharpness also uses the lower bound [[S43101]]. No conclusion about a different degeneration follows.

## Evidence

See the proof in Section 4. The rectangular theorem is an external preprint hypothesis.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
