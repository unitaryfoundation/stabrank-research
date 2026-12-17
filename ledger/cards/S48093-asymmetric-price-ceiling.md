---
id: S48093
aliases: [S48093]
kind: proposition
title: "All wire prices and rectangular pieces through three qubits obey the Liu-Zhou ceiling under the rectangular upper bound"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S41561, S43100, S43147, S48091, S48092]
assumes: []
concludes: []
related: [S43103, S43105, S43146, S48086]
proofs: [attacks/auto-S46744-shared-label/SMALL.md, attacks/auto-S46744-shared-label/verify_small.py, attacks/auto-S46744-shared-label/ASYMMETRIC.md, attacks/auto-S46744-shared-label/verify_asymmetric.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: 43a9033bc0b64c59
---

## Statement

With the hypotheses and notation of [[S48092]], let $v=d(A,B)$, $u=d(A,C)$, $t=d(B,C)>0$ at a spectral point. Under the rectangular upper bound in Amanov–van den Berg–Zuiddam, arXiv:2610.30054, Theorem 1.2,
$$
  \left(\sum n_{pq}p^{v/t}q^{u/t}\right)^t
       \le 2^{bc} 2^{b(1-t)} k^t,\qquad c=a-1/2+1/(16a),\quad a=\log_2(4/3).
$$

## Description

The rectangular upper bound gives a two-parameter region for the wire prices. A convex interpolation and three polynomial coefficients reduce the estimate to rational comparisons. The conclusion concerns the certificate given by adding individual prices via Li with the uniform stabilizer cost. Larger blocks and the spectral value of the entire sum remain open.

## Evidence

ASYMMETRIC.md and verify_asymmetric.py. The checks include 217 endpoint inequalities, 478,330 integer cases after pruning and a common-parameter refinement for seven of them.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
