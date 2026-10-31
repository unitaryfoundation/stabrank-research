---
id: S3962
aliases: [S3962]
kind: theorem
title: Free-cone-free hull layer bound in reduced form D_{k'-1}(d) + (s_max - 1)/k' binom(d, k'-1)
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2820, S3961]
assumes: []
concludes: []
related: [S3141, S2821, S3963, S3967]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round36-referee/referee-N76.md]
superseded_by:
tags: [round35, dicke, layer-hull, degree-drop, column-multiplicity]
lean:
statement_sha: f33b4578705cf4c7
---

## Statement

In the setting of `S3961`, with $D_j(d) = \sum_{i \le j} \binom{d}{i}$,
$$m_{k' - 1} + m_{k'} \le \Big(1 + \frac{s_{\max} - 1}{k'}\Big) \binom{d}{k' - 1}$$
and
$$|A \cap \Lambda_k| \le D_{k' - 1}(d) - \mathbf{1}_{0 \in \widetilde{A}} + \frac{s_{\max} - 1}{k'} \binom{d}{k' - 1}.$$

## Description

The first inequality of the chain in S3141(2). The proof is the linear combination $m_{k'-1} + m_{k'} = \frac{k'-1}{k'} m_{k'-1} + \frac{1}{k'}(m_{k'-1} + k' m_{k'})$ with S3961, then a sum over the lower slices.

S3141 sealed a further link, from this bound $b$ to $c := D_{k-1}(d) + \frac{s_{\max}-1}{k}\binom{d}{k-1}$. That link is false: at $k = 4$, $r_1 = 1$, $d = 2$, $s_{\max} = 2$ one has $b = 13/3 > 4 = c$, and $k = 5$ also fails (`attacks/round35-repair/referee-R17.md`). The route proves only $|A \cap \Lambda_k| \le c$, which is S3963. The two are not comparable in general, so both are cards.

## Evidence

Route 43, section 2, Theorem 2.1(2), proof. The case $k' = 1$ checked separately by R17. Script test: S3146 asserts this bound, not the sealed link.

## History

- 2026-10-30 created in round 35 by agent W2-I from S3141(2), first inequality.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N76.md`): Correct. Linear combination is an identity; summing lower slices gives the display. At $k' = 1$ the empty sum needs $\mathbf{1}_{0 \in \widetilde{A}} = 0$, supplied by parity (S2820(2), stated in the route). |
