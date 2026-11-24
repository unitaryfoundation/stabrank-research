---
id: S39445
aliases: [S39445]
kind: conjecture
title: Conj AND_A - the full-support rank Q(N) of the point indicator on N bits is at least c N^A for some A > 2 (superquadratic AND exponent)
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S4483]
assumes: []
concludes: []
related: [S2303, S4481, S4484, S4532, S39446]
proofs: []
referees: []
superseded_by: S39404
tags: [full-support, AND, point-indicator, uncertainty, conjecture, round60]
lean:
statement_sha: 9a51119a58cc0f97
---

## Statement

For a given $A>2$: there are $c_0>0$ and $N_0$ such that $Q(N)=\mathrm{fs}(|0^N\rangle)\ge c_0N^A$ for all $N\ge N_0$, with $Q$ as in S4483.

## Description

The AND half of the split S39446. Known: $Q(N)\ge N^2/(288\log_2N+O(1))$ (S2303(3)), $Q(N)\le7^{\lceil N/6\rceil}$ (S4532) and $\le2^{\lceil N/2\rceil}$ (S4481/S2385). Any support-uncertainty law $|\mathrm{supp}\,g|\ge2^N2^{-Cs^\gamma}$ for sums of $s$ full-support $\mathbb Z_4$ phases gives AND$_{1/\gamma}$ by taking $g=\delta_0$; conversely, by S39441(c) and S39443, AND is all that the W-tower route uses from such a law.

Restatement check: a statement about $\delta_0$ alone; independent of the W tower and of TG$'$. It is round 60 line 05's question (S39560–S39599 may hold the canonical card; merge if so). It does not imply S0023 by itself: by S4483, $\chi(f)\ge\mathrm{fs}(f)/Q(n)$ only transfers fs lower bounds relative to $Q$.

## Evidence

`attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claim 5.

## History

- 2026-11-23 created in round 60 by line 02.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); deprecated in favour of S39404 (referee).
