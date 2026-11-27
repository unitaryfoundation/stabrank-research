---
id: S35863
aliases: [S35863]
kind: question
title: QJ - is the rank of J_m = 1{|x| = 1 mod 4, |x| >= 5} over stabilizer states avoiding weight 1 superlinear? (known between m/2 - 2 and 2 m ceil(log2 m))
status: stated
priority: parked
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35860, S35861, S35862, S35540, S0030]
proofs: []
referees: []
superseded_by:
tags: [W-state, junk, giant-web, open, layer-1]
lean:
statement_sha: df04850f55b85d1d
---

## Statement

Let $J_m=\mathbf 1_{\{x\in\mathbb F_2^m:\ |x|\equiv1\ (4),\ |x|\ge5\}}$ and let $\chi_{\neg1}(J_m)$ be the least $K$ such that $J_m=\sum_{t=1}^Kc_tt$ with stabilizer states $t$ whose supports are disjoint from $\{x:|x|=1\}$. Is $\chi_{\neg1}(J_m)/m\to\infty$?

## Description

Known: $\frac m2-2\le\chi(J_m)\le\chi_{\neg1}(J_m)\le2m\lceil\log_2m\rceil$ (lower bound from $W_m=\sigma_m-J_m$, [[S0030]]; upper bound [[S35860]]). A yes is necessary for the W-stability conjecture S35861 (S35862(d)); a no means $W_m$ has $O(m)$-term decompositions in which only the sieve pair touches weight 1, which refutes S35861 and closes the face route to $\chi(D^n_2)/n\to\infty$.

Flat version: is the least number $\alpha(m)$ of flats partitioning $\mathrm{Odd}_m\setminus\{|x|=1\}$ of order $m\log m$? The intersection argument (flats meeting the face $x_i=1$ avoid $e_i$ and cover the other points of an $(m-2)$-dimensional flat) gives only $\alpha(m)\ge m-2$; binary splitting gives $\alpha(m)\le m\lceil\log_2m\rceil$. Signed stabilizer combinations may be cheaper than partitions, so the flat version does not decide the question.

## Evidence

`attacks/round54-second-layer/03-adversary.md`, Sections 1.2, 1.3 and 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md` **partial**: [[S40802]](a) proves optimal decompositions of W_m have max dim V_w <= m^(1/2+o(1)), whereas zero-sum-free O(m log m) decompositions from [[S36060]] can have > 4/5 of terms avoiding weight 1 with Delta_w = m - O(log m); leaves open whether O(m) terms suffice for chi_(not 1)(J_m).

## History

- 2026-11-22 created in round 54 by line 03.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
