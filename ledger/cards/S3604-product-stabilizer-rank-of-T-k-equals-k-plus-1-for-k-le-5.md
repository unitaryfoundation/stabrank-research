---
id: S3604
aliases: [S3604]
kind: theorem
title: product-stabilizer rank W_k(T^k) = k + 1 for 1 <= k <= 5; hence 6/5 <= rho <= 6^(1/5)
status: refereed
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S3600, S3603]
assumes: []
concludes: []
related: [S0011, S3605]
proofs: [attacks/round33-xenon/01-hword-dictionaries.md#4-the-product-stabilizer-rank-of-totimes-k-for-kle5-s3604-and-the-data-for-6le-kle10-s3605]
referees: [attacks/round33-xenon/02-referee-01.md, attacks/round36-referee/referee-N108.md]
superseded_by:
tags: [T-state, product-rank, exact-value, Vandermonde, round33, xenon]
statement_sha: 1ecd7183b91d9753
---

## Statement

$W_k=k+1$ for $1\le k\le5$: the least number of product stabilizer states whose span contains $T^{\otimes k}$ is $k+1$ for $k\le5$. Consequently $6/5\le\rho\le6^{1/5}\approx1.431$, i.e. the six-ray-line exponent $\log_2\rho$ lies in $[0.263,\,0.517]$.

## Description

Lower bound from the hyperplane-cover floor (S3603): $W_1=2$ and $W_k\ge W_{k-1}+1$. Upper bound by Vandermonde: the six pure powers $d^{\otimes k}$ of the stabilizer rays lie in $\mathrm{Sym}^k(\mathbb C^2)$, of dimension $k+1$, and any $k+1$ of them are independent because their slopes are distinct, so for $k+1\le6$ they span the symmetric subspace, which contains $u^{\otimes k}$. The upper bound on $\rho$ is $W_5^{1/5}$ by submultiplicativity. Compare $\chi(T^{\otimes k})=2,3,4,6$ for $k=2,\dots,5$ (S0005, S0010, S0011): the product restriction costs exactly one extra term at each of $k=2,3,4$ ($W_k=\chi(T^{\otimes k})+1$) and nothing at $k=5$ ($W_5=\chi(T^{\otimes5})=6$). For $k\ge6$ the Vandermonde set runs out of slopes and the exact value is open (S3605).

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Section 4 (proof); attacks/round33-xenon/data/hword/README.md (table "Lower-bound chain and the W_k table"; the minimal solutions for $k\le5$ are classified there, with the Vandermonde set unique at $k=5$, a computational statement not re-run in this repository); attacks/round33-xenon/data/hword/results/decompositions/W_k5.json re-verified by attacks/round33-xenon/scripts/verify_words.py (log attacks/round33-xenon/logs/verify_words.log).

## History

- 2026-10-27 created in round 33 (xenon); proof written by the coordinator from the two ingredients used informally in the sibling repository.
- 2026-10-27 refereed by an independent agent, attacks/round33-xenon/02-referee-01.md (Correct with remark; the requested Description wording fix applied, Statement untouched); status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N108.md`): Correct. $W_1=2$; floor gives $W_k\ge k+1$; $k+1\le6$ distinct-slope powers span $\mathrm{Sym}^k$. Numerics $1.431$, $0.263$, $0.517$ rechecked. |
