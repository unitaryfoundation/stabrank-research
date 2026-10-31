---
id: S3607
aliases: [S3607]
kind: lemma
title: substitution lemma - order j and cost c give W_(k+j-1) <= c W_k and rho <= c^(1/(j-1)); conversely c >= ceil(W_j / 2)
status: refereed
priority: normal
created: 2026-10-27
date: 2026-10-27
round: attacks/round33-xenon
uses: [S3600, S3606]
assumes: []
concludes: []
related: [S3608]
proofs: [attacks/round33-xenon/01-hword-dictionaries.md#5-substitutions-s3606s3609]
referees: [attacks/round33-xenon/02-referee-01.md, attacks/round36-referee/referee-N108.md]
superseded_by:
tags: [word-dictionary, substitution, upper-bound, lower-bound, round33, xenon]
statement_sha: 5c4a5ff6d6b53a50
---

## Statement

Let $\Phi$ be a substitution of order $j$ and cost $c$ for the six-ray line. Then $W_{k+j-1}\le c\,W_k$ for every $k\ge1$, hence $\rho\le c^{1/(j-1)}$ and $c_T\le\log_2(c)/(j-1)$. Conversely every substitution of order $j$ has cost $c\ge\lceil W_j/2\rceil$.

## Description

Upper bound: apply $\Phi$ to the first tensor factor of a $W_k$-word identity for $u^{\otimes k}$; each word $w_1\otimes\cdots\otimes w_k$ becomes $\Phi(w_1)\otimes w_2\otimes\cdots\otimes w_k$, a combination of at most $c$ words of length $k+j-1$. Iterating from $W_1=2$ gives $W_{1+l(j-1)}\le2c^l$. Lower bound: any two distinct letters span $\mathbb C^2\ni u$, so $u^{\otimes j}=\Phi(u)$ lies in the span of their two images and $W_j\le2c$. The lower bound is what turns the computed values and bounds of $W_j$ (S3604, S3605) into the exclusion S3608.

## Evidence

attacks/round33-xenon/01-hword-dictionaries.md, Section 5 (proof); attacks/round33-xenon/data/hword/README.md ("Substitutions", "Lower bound").

## History

- 2026-10-27 created in round 33 (xenon); proof written by the coordinator.
- 2026-10-27 refereed by an independent agent, attacks/round33-xenon/02-referee-01.md (Correct); status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N108.md`): Correct. $\Phi$ on first factor gives $W_{k+j-1}\le cW_k$; two letters give $W_j\le2c$. The $c_T$ clause is not in the route's lemma but is one line from S3600, which is in `uses`. |
