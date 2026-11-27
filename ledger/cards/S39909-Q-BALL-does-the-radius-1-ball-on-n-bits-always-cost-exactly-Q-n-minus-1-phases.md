---
id: S39909
aliases: [S39909]
kind: question
title: Question BALL - is beta(n) = fs(radius-1 Hamming ball on n bits) equal to Q(n-1) for every n (true for n <= 5)? first open cases n = 6, 7, where Q first beats the tower
status: stated
priority: parked
date: 2026-11-23
round: attacks/round61-gain
uses: [S39900]
assumes: []
concludes: []
related: [S39902, S39901, S39906, S39907, S4532, S39526]
proofs: []
referees: []
superseded_by:
tags: [full-support, W-state, gain, ball, small-cases, question, round61]
lean:
statement_sha: 34699ed55a4dc843
---

## Statement

With the notation of S39900: is $\rho(n)=1$, i.e. $\beta(n)=Q(n-1)$, for every $n\ge1$? In particular, is $\beta(6)=Q(5)$, and is $\beta(7)=Q(6)$?

## Description

Known (S39907): $\rho(n)=1$ for $n\le5$; $\beta(6)\in[Q(5),8]$ with $Q(5)\in[5,7]$; $\beta(7)\le2\beta(5)=8$ with $Q(6)\le7$ (S4532).

Readings (PROVED from S39906).
- **Yes** gives $G(m)\le2$ for every $m$. That refutes GAIN$_\infty$ (S39902) and GAIN$_\eta$ (S39901), and makes FSW the AND bound on $m-1$ bits up to a factor 2. It would settle round 60's 06/07 disagreement on the side of "direction 1 = direction 2".
- **Yes at $n=7$** needs a ball analogue of the seven-phase gadget of S4532. The splitting only gives $\beta(7)\le8$, and $\beta(7)\ge\beta(6)\ge Q(5)$.
- **No at one $n$** says nothing asymptotic. **No with $\rho(n)\to\infty$** is S39902.

Restatement check.
- Not implied by any card: the cases $n\le5$ come from the mod-4 coincidence $B_3=\frac12(1+(-1)^{e_2})$ and the splitting, in the range where $Q$ equals the tower.
- Not a restatement of S39902: it asks for exact equality.
- A finite computation at $n=6,7$ (exact $Q(5)$, $Q(6)$, $\beta(6)$, $\beta(7)$) would decide the first cases. This round does no numerics.

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §2.

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
