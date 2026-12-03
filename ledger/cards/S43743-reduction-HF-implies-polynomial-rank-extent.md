---
id: S43743
aliases: [S43743]
kind: theorem
title: reduction - Conjecture HF (S43742, polynomial well-conditioned stabilizer frames) gives a positive answer to S42120, S_opt(k) <= A^2 k^(2C)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-ill-conditioned-cluster
uses: [S0001, S2301]
assumes: [S43742]
concludes: [S42120]
related: [S42121, S42216, S39565]
proofs: [attacks/auto-S42216-ill-conditioned-cluster/README.md#03-frame-conjecture]
referees: [attacks/auto-S42216-ill-conditioned-cluster/referees.md#03-referee-s43743]
superseded_by:
tags: [reduction, extent, rank-extent, conditioning, NORM-BASED]
lean:
statement_sha: b965ba4f442270f2
---

## Statement

If Conjecture HF ([[S43742]]) holds with constants $A,C$, then $\mathcal S_{\rm opt}(k)\le A^2k^{2C}$ for every $k\ge1$, where $\mathcal S_{\rm opt}$ is the optimal rank-extent function of [[S42120]]; so S42120 has a positive answer.

## Description

Proof (`README.md#03-frame-conjecture`). A vector $v\ne0$ with $\chi(v)\le k$ lies in the span of $t\le k$ stabilizer states. HF gives a frame $U$ with $v=\sum_uc_uu$. Then $\|v\|^2\ge\lambda_{\min}(G(U))\|c\|_2^2$, and $\xi(v)\le\|c\|_1^2\le|U|\,\|c\|_2^2\le A^2t^{2C}\|v\|^2$ ([[S2301]] for $\xi$). NORM-BASED.

With [[S42121]] it gives the goal [[S41800]].

## Evidence

`attacks/auto-S42216-ill-conditioned-cluster/README.md#03-frame-conjecture`.

## History

- 2026-12-02 created by agent E (claim S42216, pull request 121), status proved.
- 2026-12-02 refereed Correct with minor remarks by a fresh referee (`03-referee-S43743.md`): every step and the constants checked, the side claims (S39565, S42216, S41800 through S42121) verified; no fix to this card. Its optional remarks on the wording of S43742's Description were applied there.
