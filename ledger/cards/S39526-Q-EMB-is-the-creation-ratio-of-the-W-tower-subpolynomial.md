---
id: S39526
aliases: [S39526]
kind: question
title: Question EMB - at a fixed height J, is the creation ratio F_J(m) / fs(|0^(J(m-2))>) of the W tower at most m^o(1)? yes means skeleton uncertainty in phase-count form is exponent-equivalent to the AND bound; no means it is strictly easier, with the gain a tower-rank bound
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2303, S39522]
assumes: []
concludes: []
related: [S39520, S39521, S39524, S4484, S4483, S4485]
proofs: []
referees: []
superseded_by:
tags: [W-tower, uncertainty, AND, full-support, direct-sum, question]
lean:
statement_sha: 94f78ecc49a8fe2f
---

## Statement

With $F_J(m)$ as in S39522: is there, for every fixed $J\ge1$, a bound $F_J(m)\le m^{o(1)}\,\mathrm{fs}(|0^{J(m-2)}\rangle)$ as $m\to\infty$?

## Description

The line-04 question ("is skeleton uncertainty easier than QUP?") in its sharpest phase-count form. By S39522 the creation ratio $\rho_J(m)=F_J(m)/\mathrm{fs}(|0^{J(m-2)}\rangle)$ lies in $[\max\{1,\chi/a\},\,2^J\chi]$, with $\chi=\chi(W_m^{\otimes J})$ and $a=\mathrm{fs}(|0^{J(m-2)}\rangle)$. Termwise pricing (S4483) only gives $\rho_J\le2^J\chi$; the question is whether cancellation across terms brings it down to $m^{o(1)}$.

Readings (PROVED from S39522 unless marked).
- **Yes:** class skeleton uncertainty $F_J(m)\ge m^e$ and the AND bound $a(N)\ge N^{e-o(1)}$ are equivalent at every fixed height. The skeleton route is then exactly direction 2 (round 60 line 05).
- **Yes, with the product law at height $J$** ($\chi\ge m^{J-o(1)}$): then $a(N)\ge N^{J-o(1)}$. "Yes for all $J$" together with the product law at all fixed heights makes the AND rank superpolynomial.
- **No, with $\rho_J(m)\ge m^\eta$:** this gives only $\chi(W_m^{\otimes J})\ge2^{-J}m^\eta$, a polynomial tower bound of the kind rounds 55–57 already prove for small $\eta$. The gain is a direct-sum gain, as in S4484.
- **Sufficient for no:** $a(N)\le N^A$ along a sequence and $\chi(W_m^{\otimes J})\ge m^{A+\eta}$ at some fixed $J$. Then skeleton uncertainty holds at exponent $A+\eta$ while QUP fails above $A$.

Restatement check.
- Not finishing in either direction. "Yes" makes the route depend entirely on the AND exponent. "No" adds only a tower-rank lower bound, which is the original problem.
- Not a restatement of S39524. SC is about one optimal decomposition and its slices; EMB is about the full-support rank of the target.
- Small evidence (SKETCH): $\mathrm{fs}(D^4_1)=4=Q(4)$ (S4485), so the creation ratio is 1 at the smallest case on the full domain.

## Evidence

`attacks/round60-skeleton-uncertainty/04-embedding-adversary.md` §1.4.

## History

- 2026-11-23 created in round 60 by line 04 (embedding adversary).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
