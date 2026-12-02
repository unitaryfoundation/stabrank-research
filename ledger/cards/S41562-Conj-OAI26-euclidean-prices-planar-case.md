---
id: S41562
aliases: [S41562]
kind: theorem
title: OAI26 Euclidean prices, planar case - a spectral point whose spectral distances are the Euclidean distances divided by the half-perimeter of the hull
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561, S41563, S41564, S42165]
related: [S41563, S41564, S41565, S41801]
proofs: [attacks/round65-exponent/liu-zhou-source-check.md, "https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf"]
referees: [attacks/auto-S41801-referee-oai26-prices/04-referee-S41801-U4.md, attacks/auto-S41801-referee-oai26-prices/03-referee-S41801-U3.md, attacks/auto-S41801-referee-oai26-prices/02-referee-S41564.md, attacks/auto-S41801-referee-oai26-prices/01-referee-S41563.md]
superseded_by:
tags: [asymptotic-spectrum, tensor, literature, OAI26, round64]
lean:
statement_sha: 4f3c760b5d856edc
---

## Statement

For every finite noncollinear set $J\subset\mathbb R^2$ there is a spectral point $\phi$ on the party set $J$ ([[S41561]]) with $W(J)\,d_\phi(a,b)=\|a-b\|_2$ for all $a,b\in J$, where $W(J)$ is half the perimeter of the convex hull of $J$.

## Description

On a finite noncollinear planar set $J$, the price of a binary wire is its Euclidean length and its price is also $W(J)$ times the log spectral value. The planar mean width in the normalization of the paper equals half the perimeter. [OpenAI, Theorem 1.1(1),(2), November 24 release](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf)

Together with [[S41563]] and [[S41564]] it gives the strict-gap point [[S41565]] ([[S41566]]), hence $c_T>0$ ([[S41569]]) and the goal.

Example. For three points the distances form a star metric with $d(A,B)+d(B,C)+d(C,A)=2$, and the quantum functionals of Christandl, Vrana and Zuiddam with weights on single parties realise every such metric ($d(a,b)=\theta_a+\theta_b$). So the case $|J|=3$ is known. For four points in general position the Euclidean metric is not a tree metric, and the existence result supplies the required spectral point.

## Evidence

Liu and Zhou, `hexagon:2611.01073v1`, page 4. Consistency checks: `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Section 4.

## History

- 2026-11-26 created from the quotation in Liu–Zhou. To settle: obtain the OpenAI manuscript and referee Theorem 1.1.
- 2026-11-27 Settled from the cited preprint, Theorem 1.1(1),(2). The source comparison is recorded in `attacks/round65-exponent/liu-zhou-source-check.md`.
- 2026-12-02 referee U4 (`attacks/auto-S41801-referee-oai26-prices/04-referee-S41801-U4.md`, Section 6), fresh context: the card follows from Theorem 1.1(1),(2) with $S=J$ over $\mathbb C$; Correct given the existence of spectral flats (preprint Theorem 1.2, carded as [[S42165]], added to `uses`) and the units U1 to U3 of the same claim (files 01 to 03, all Correct: Section 2, Theorem 3.1, Corollary 3.4, the mean-width law). Only a flat of dimension 2 is needed here: on $J$ the flat's prices are $\delta(J)\log_2F_J$ and the mean-width law with $D=2$ gives $\delta(J)=W(J)$. Refereed given [[S42165]] (agent D's claim pull request 26).
