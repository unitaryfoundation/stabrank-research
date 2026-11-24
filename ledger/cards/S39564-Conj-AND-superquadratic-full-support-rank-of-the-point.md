---
id: S39564
aliases: [S39564]
kind: conjecture
title: Conj AND_(2+eps) - the full-support rank of |0^n> is at least c n^(2+eps); equivalent to support uncertainty with exponent below 1/2 for all full-support phase sums
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0039]
assumes: []
concludes: []
related: [S39560, S0067, S2303, S3444, S4532, S0069, S4531, S39561, S39562]
proofs: []
referees: []
superseded_by: S39404
tags: [AND, quadratic-uncertainty, full-support, open, round60]
lean:
statement_sha: 30dd4e792d165007
---

## Statement

There are $\epsilon>0$ and $c>0$ such that $\mathrm{fs}(|0^n\rangle)\ge c\,n^{2+\epsilon}$ for all $n\ge1$, where $\mathrm{fs}(|0^n\rangle)$ is the least number of Clifford phases on $\mathbb F_2^n$ ([[S0039]]) whose span contains $\delta_0$.

## Description

Known: $n^2/(32\log_2(2n))\le\mathrm{fs}(|0^n\rangle)\le7^{\lceil n/6\rceil}$ ([[S3444]], [[S4532]]); so the open gap at the exponent is the factor $\log n$ plus any $n^\epsilon$.

Restatement check (round 60, line 05).
- By [[S39560]] this is equivalent to the support form of the quadratic uncertainty principle with exponent $\gamma=1/(2+\epsilon)<\frac12$ for every combination of full-support phases on every affine space, i.e. the brief's absolute SUP for full-support terms. A round-60 line 01 card stating that SUP should be merged with this one.
- It is implied by [[S0067]] at exponent below $\frac12$ (the peak form, equivalent to the same bound for the fidelity-$\frac12$ problem), which is what every norm argument proves; the converse is open.
- Sufficient increment forms (S9081 of round 51, dense code clusters along the S9004 chain) are restatement-level.
- It mentions no W or T state, so it is not a restatement of [[S0023]], [[S38253]], [[S38721]], [[S39264]] or [[S39024]].
- It does not imply [[S0023]] by any known route: the extent half is missing ([[S39565]]), and the W-tower transfer needs bounds on term codimension that fail under exponential forms ([[S39562]]).

## Evidence

`attacks/round60-skeleton-uncertainty/05-and-exponent.md`, sections 1.1–1.3 and 2(A).

## History

- 2026-11-23 created in round 60 by line 05.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); deprecated in favour of S39404 (referee).
