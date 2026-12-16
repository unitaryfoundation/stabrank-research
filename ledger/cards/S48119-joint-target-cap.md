---
id: S48119
aliases: [S48119]
kind: proposition
title: "A necessary dimension gap for three-party stabilizer maps at a common center"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S41561, S48117, S48118]
assumes: []
concludes: []
related: [S43105]
proofs: [attacks/auto-S46744-shared-label/JOINT.md, attacks/auto-S46744-shared-label/verify_joint.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 1ba96702f27d7ab8
---

## Statement

Assume the log prices of [[S48118]] extend to a fourth site at distances $a_i$ from the three sites, allowing a common positive scaling of the extended log prices. Then every input $v$ with $Dv\ne0$ satisfies
$$\log_2\phi(Dv)\le B+h\left(d_0-\sum_i e_i\right).$$
In particular if every $r_i\le k$, the ratio $\phi(Dv)/K(D)$ is at most two, independently of the number of inputs.

## Description

Common checks identify a string known at all three parties. Condition on it and bound the local ranks from the Choi cut containing that party and the input reference. Send the compressed registers from the common center.

## Evidence

JOINT.md, Section 4. The common-center assumption concerns all tensor prices, in addition to the distances.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
