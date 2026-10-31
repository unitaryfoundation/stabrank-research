---
id: S3603
aliases: [S3603]
kind: theorem
title: hyperplane-cover (restriction) floor - letters covered by t hyperplanes avoiding v give R_k >= t/(t-1) R_(k-1); for the six-ray line W_k >= W_(k-1) + 1 and rho >= 6/5
status: refereed
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S3600]
assumes: []
concludes: []
related: [S3602, S0018]
proofs: [attacks/round33-xenon/01-hword-dictionaries.md#3-two-floors-for-word-dictionaries-s3602-s3603]
referees: [attacks/round33-xenon/02-referee-01.md, attacks/round36-referee/referee-N108.md]
superseded_by:
tags: [word-dictionary, lower-bound, restriction, product-rank, round33, xenon]
statement_sha: a3cb68fdaae0252e
---

## Statement

Let $(V,v)$ be a word dictionary and $H_1,\dots,H_t$ hyperplanes of $V$ with $v\notin H_i$ and $L(V)\subseteq H_1\cup\cdots\cup H_t$. Then for every $k\ge2$ with $R_k(V,v)<\infty$, every tensor position $j\in\{1,\dots,k\}$ and every $i$, the number of words in any identity for $v^{\otimes k}$ with $R_k$ words whose $j$-th letter lies in $H_i$ is at most $R_k-R_{k-1}$. Consequently $R_{k-1}\le R_k-\lceil R_k/t\rceil$, i.e. $R_k\ge\frac{t}{t-1}R_{k-1}$, and $\gamma(V,v)\ge\log_2\!\big(\tfrac{t}{t-1}\big)/m$. For the six-ray line ($t=6$): $W_k-\lceil W_k/6\rceil\ge W_{k-1}$, $W_k\ge W_{k-1}+1$ and $\rho\ge6/5$.

## Description

Apply, in position $j$, a functional with kernel $H_i$ and value $1$ on $v$: the words whose $j$-th letter lies in $H_i$ vanish, the others become a word identity for $v^{\otimes(k-1)}$. It is the word-dictionary version of the restriction argument of S0018. For the six-ray line each letter spans its own line, so $t=6$; this is the source of every lower bound on the product-stabilizer rank $W_k$ in this round: $W_k\ge k+1$ (sharp for $k\le5$, S3604), and the chain $W_7\ge12$, $W_8\ge15$, $W_9\ge18$, $W_{10}\ge22$ from the computed $W_6\ge10$ (S3605). It also drives the exhaustive searches: a minimal solution with $W_k=W_{k-1}+1$ words has every letter at most once per column (Latin structure), and removing a letter of maximal multiplicity leaves a minimal solution one size down.

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Section 3 (proof); attacks/round33-xenon/data/hword/README.md ("The restriction lemma"); attacks/round33-xenon/data/wiki-page-2026-10-16.md, Section 8.2.

## History

- 2026-10-27 created in round 33 (xenon), transcribed from the sibling repository ("restriction lemma", 2026-10-15/16).
- 2026-10-27 refereed by an independent agent, attacks/round33-xenon/02-referee-01.md (Correct); status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N108.md`): Correct. Functional with kernel $H_i$ applied in position $j$ gives an identity with at most $R_k-$killed words; pigeonhole over $t$ hyperplanes gives the rest. All clauses rechecked, including the $\gamma$ limit and $t=6$. |
