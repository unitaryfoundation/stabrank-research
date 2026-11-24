---
id: S39444
aliases: [S39444]
kind: conjecture
title: Conj SBP_a - at every W-tower stall in the capped window some optimal decomposition has, on some block, mean single-block price (sigma of S39443) at most m^a
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S39443]
assumes: []
concludes: []
related: [S38190, S38251, S38850, S39220, S39222, S39446, S39447]
proofs: []
referees: []
superseded_by: S39660
tags: [W-tower, stall, full-support, price, conjecture, round60]
lean:
statement_sha: 675638bb88a6b576
---

## Statement

There are $a\ge0$, $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all $m\ge m_0$ and $1\le j\le3\log_2m/\log_2(1+\delta)$ with $\chi(W_m^{\otimes j})<m^{2+\epsilon}$ and $\chi(W_m^{\otimes(j+1)})<(1+\delta)\chi(W_m^{\otimes j})$, some optimal decomposition $T$ of $W_m^{\otimes(j+1)}$ and some block $C_b$ satisfy, after the parity projection $\frac12(I-Z^{\otimes m}_{C_b})$ of S38850(a),
$$\frac1{|T|}\sum_{t\in T}\sigma_{t,b}\ \le\ m^a,$$
where $\sigma_{t,b}$ is the price $\sigma_t$ of S39443 for the block $C=C_b$ and $\Psi=W_m^{\otimes j}$ on the other blocks.

## Description

The W-specific half of the split that finishes TG$'$ through uncertainty (S39446). It asks that a stall have one block on which the terms' marginals are, on average over the unit slices, cheap to convert into full-support phases: few hull-type missing units in a $Q$-moment, and almost no spread small-support terms (S39447). Twists and entanglement are irrelevant to it (S39443).

Restatement checks.
1. TG$'$ implies SBP$_a$ vacuously (no stall in the window); SBP$_a$ alone does not imply TG$'$: if $Q(N)=N^{2+o(1)}$, S39443 certifies only $m^{2-a+o(1)}$.
2. The form "mean price at most $Q(m-2)/(2m^{2+\epsilon})$" would be a restatement of TG$'$ (with S39443 it says $|T|\ge m^{2+\epsilon}$); SBP$_a$ keeps the bound free of $Q(m-2)$.
3. Not a witness/collapse form (S38721) and not a scalar law (S39063, S39064).
4. Calibrations: products and pair decompositions are not stalls; complete or $Z$-twisted terms, the $GL_m$ family of S38253(i) and $f_4$ have price 1. Nothing known refutes it.
5. If $Q(N)\le N^{A'}$ it is trivial for $a\ge A'$; it is useful only with $a<A-2-\epsilon$ for the true lower exponent $A$ of $Q$.

## Evidence

`attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claims 5 and 7.

## History

- 2026-11-23 created in round 60 by line 02.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); deprecated in favour of S39660 (referee).
