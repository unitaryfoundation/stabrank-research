---
id: S0709
aliases: [S0709]
kind: proposition
title: the Hadamard length bound l(V) <= M log2 M is attained at every power of 2 (sieve tower, V4 tower)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0124, S0125, S0940, S4180]
assumes: []
concludes: []
related: [S0392, S0717, S0546]
proofs: [attacks/round29-depth/05-gap-lemma.md]
referees: [attacks/round29-depth/13-referee-05.md]
superseded_by:
tags: [lattice, smith-normal-form, length, sieve-tower]
lean:
statement_sha: 3f605790e1dc4e78
---

## Statement

For every $m\ge1$, $\ell(V_2^{\otimes m})=m2^m$ and $\ell(V_4^{\otimes m})=2m4^m$; that is, $\ell(V)=M\log_2M$ for these spans of dimension $M=2^m$, resp. $4^m$, so the bound $\ell(V)\le M\log_2M$ of [[S0103]] is attained at every power of $2$.

## Description

By [[S0124]] the elementary divisors of a product with a rigid factor are the sums $a_i+a'_j$; $V_2$ has $[0,2]$ ([[S0125]]) and $V_4$ has $[0,2,2,4]$ ([[S0546]]), so $V_2^{\otimes m}$ has $2|S|$, $S\subseteq[m]$, summing to $m2^m$, and $V_4^{\otimes m}$ has sums of $m$ entries of $[0,2,2,4]$, summing to $m\cdot8\cdot4^{m-1}$. Consequence: an improvement of the trivial $A(M)\le M\log_2M$ cannot come from the sum of the exponents; it must exploit that $a_{\max}$ is a single exponent. Profiles in the known extremes: $a_{\max}=2\ell/M$ (towers), $a_{\max}=\ell$ (cyclic chains); padding by fresh point states makes $\ell/M$ arbitrarily small, so no law of the form $a_{\max}\le f(\ell/M)$ holds, and the sieve tower ($N_{\ge2m}=1$) refutes every law $\#\{i:a_i\ge j\}\ge2^{(j-C)/2}$ for all $j$.

## Evidence

`attacks/round29-depth/05-gap-lemma.md` Proposition 1.1 and Section 5.

## History

- 2026-10-10 created and proved in round 29 by route 05.
- 2026-10-10 refereed Correct by round 29 route 13 (`attacks/round29-depth/13-referee-05.md` Section 5): rigidity of $V_2$, $V_4$ and their powers makes S0124 applicable; $\sum_S2|S|=m2^m$ and $8m4^{m-1}=2m4^m$ checked. Effective status capped by the `proved` computation S0546. Status set to refereed.
- 2026-10-12 archived by the coordinator (ledger review): correct, but it serves the universal exchange law or the qubit-count bounds on $a_{\max}$, both closed by [[S0664]] and [[S0667]]; no open card depends on it.
- 2026-10-30 Edge S0103 re-pointed to S4180: the bound $\ell(V)\le M\log_2M$ stands; the sealed Statement still names S0103; see attacks/round36-referee/Y2-report.md.
