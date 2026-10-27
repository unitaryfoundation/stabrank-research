---
id: S3608
aliases: [S3608]
kind: theorem
title: no substitution of order 2 to 9 on the six-ray line beats QPG - every such Phi has c^(1/(j-1)) >= 3^(1/4), equality only possible at j = 9, c = 9
status: refereed
priority: archived
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S0006, S3600, S3604, S3605, S3606, S3607, S3609]
assumes: []
concludes: []
related: [S0006, S3612, S3610]
proofs: [attacks/round33-xenon/01-hword-dictionaries.md#5-substitutions-s3606s3609]
referees: [attacks/round33-xenon/02-referee-01.md]
superseded_by:
tags: [T-state, word-dictionary, substitution, barrier, archived-route, round33, xenon]
statement_sha: a9216d83607b5c48
---

## Statement

For every $2\le j\le9$, every substitution $\Phi$ of order $j$ for the six-ray line has cost $c(\Phi)$ with $c(\Phi)^{1/(j-1)}\ge3^{1/4}$, with equality possible only for $j=9$ and $c=9$. Hence no substitution of order at most $9$ certifies $\rho<3^{1/4}$, i.e. an exponent below the QPG value $\log_2(3)/4\approx0.3963$ for $T$; the first order not excluded is $j=10$, which would need $W_{10}=22$ exactly and a substitution of cost $11$.

## Description

Beating QPG needs $c<3^{(j-1)/4}$, i.e. $c\le1,1,2,2,3,5,6,8$ for $j=2,\dots,9$ (the thresholds $3^{(j-1)/4}$ are $1.316,1.732,2.280,3,3.948,5.196,6.839,9$). The pair bound $c\ge\lceil W_j/2\rceil$ (S3607) with $W_2,\dots,W_5=3,4,5,6$ (S3604) and $W_6,\dots,W_9\ge10,12,15,18$ (S3605) gives $c\ge2,2,3,3,5,6,8,9$ for $j=2,\dots,9$. The pair bound exceeds this threshold at every $j$, so no order $\le9$ beats QPG; equality $c^{1/(j-1)}=3^{1/4}$ is only possible where $3^{(j-1)/4}$ is an integer, $j=5$ ($c=3$) and $j=9$ ($c=9$), and at $j=5$ the exhaustive computation S3609 gives $c\ge4$. This is the $\pi/8$ counterpart of Bevins's face-centre recursion (S3612: order 5, cost 8 on a two-qubit dictionary, exponent $3/8$): the analogous recursion does not exist here below order 10, and the structural reason is S3610 (no overcomplete two-qubit plane for the $\pi/8$ state). Archived: closes the "Bevins substitution for $T$" route; reopen only with an exact value of $W_{10}$.

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Section 5 (proof); attacks/round33-xenon/data/hword/README.md ("Exponent implications"); attacks/round33-xenon/data/wiki-page-2026-10-16.md, Section 8.4.

## History

- 2026-10-27 created in round 33 (xenon); the case table is the coordinator's, the ingredients are S3604, S3605, S3607, S3609.
- 2026-10-27 refereed by an independent agent, attacks/round33-xenon/02-referee-01.md (Correct with remark; the requested Description wording fix applied, Statement untouched); status set to refereed.
