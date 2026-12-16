---
id: S48106
aliases: [S48106]
kind: proposition
title: "First-map entanglement cost for pricing stabilizer pieces"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48102, S48105]
assumes: []
concludes: []
related: [S48086, S43147]
proofs: [attacks/auto-S46744-shared-label/MIXED.md, attacks/auto-S46744-shared-label/verify_mixed.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, degeneration]
statement_sha: a105549ecb5c1457
---

## Statement

For output stabilizer pieces with the assumptions of S48102 and $m$ input labels, put $t=d(B,C)>0$, $U=2^{d(A,C)/t}$, $V=2^{d(A,B)/t}$, $K=(U+V)/3$. Include each site in $S$ independently with probability $2-V/K$ and let $R$ be the average of $r_S(L_jv_a)$ over labels and cuts. Then $(\sum_i\phi(Y_i)^{1/t})^t/(m^t2^{n(1-t)})\le R^t 2^{n\max(0,t\log_2 K+t-1)}$ for all sufficiently large $j$.

## Description

Average the simultaneous lower bounds on the mixed ranks. Each AB pair contributes $V/K$ and each AC pair $U/K$. Under the rectangular input in S48086 an improvement over the Liu–Zhou rate by this separate pricing needs exponential average rank.

## Evidence

Section 3 of MIXED.md. This concerns the separate prices, not the full spectral value of the sum.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
