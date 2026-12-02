---
id: S43743
aliases: [S43743]
kind: theorem
title: reduction - Conjecture HF (S43742, polynomial well-conditioned stabilizer frames) gives a positive answer to S42120, S_opt(k) <= A^2 k^(2C)
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-ill-conditioned-cluster
uses: [S0001, S2301]
assumes: [S43742]
concludes: [S42120]
related: [S42121, S42216, S39565]
proofs: [attacks/auto-S42216-ill-conditioned-cluster/README.md#03-frame-conjecture]
referees: []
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
