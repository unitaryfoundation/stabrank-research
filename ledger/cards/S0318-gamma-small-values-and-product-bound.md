---
id: S0318
aliases: [S0318]
kind: proposition
title: gamma(1,b) = gamma(2,b) = ceil(b/2); ceil(max(a,b)/2) <= gamma(a,b) <= ceil(a/2) ceil(b/2); gamma(3,3) <= 3
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0030]
related: []
proofs: [writeup/series/06_second_layer.tex]
referees: [attacks/round36-referee/referee-N70.md]
superseded_by:
tags: [W-state, upper-bound]
statement_sha: ab9faa4d77444138
---

## Statement

$\gamma(1,b)=\gamma(2,b)=\lceil b/2\rceil$, and in general $\lceil\max(a,b)/2\rceil\le\gamma(a,b)\le\lceil a/2\rceil\lceil b/2\rceil$. At $(3,3)$ the product bound $4$ is not tight: with $u$ the indicator of the odd-weight strings of three bits and $v$ the vector with amplitude $(-1)^{\binom{|x|}2}$ on them, $\delta_{3,1}\otimes\delta_{3,1}=\frac12(u\otimes u+v\otimes v)-|111\rangle\otimes|111\rangle$, so $\gamma(3,3)\le3$.

## Description

Note 6, Proposition 5. Upper bound by the product of optimal $W$ decompositions; lower bound by restriction to one side and the $W$ theorem ([[S0030]]). The block identity at $(3,3)$ is the seed of the constructions [[S0319]] and is one of the exactly two three-term decompositions of $\psi_{3,3}$ ([[S0321]]).

## Evidence

`writeup/series/06_second_layer.tex` (Proposition 5).

## History

- 2026-10-02 card created from Note 6 of the Dicke series.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N70.md`): Correct. $W$ theorem, restriction, product bound; the $(3,3)$ identity expanded by hand, and $u,v$ are stabilizer states. |
