---
id: S0360
aliases: [S0360]
kind: theorem
title: a_max(V) <= C log2 dim V for all stabilizer-spanned V (S0132) gives chi(D^n_5) >= n^(2+eps)
status: refereed
priority: archived
date: 2026-10-03
round: attacks/round25-exchange
uses: [S0001, S0004, S0100, S4235]
assumes: [S0132]
concludes: [S0045]
related: [S0112, S0131]
proofs: [attacks/round25-exchange/02-rigid-spans.md, attacks/round25-exchange/01-basis-exchange.md]
referees: [attacks/round37-referee/referee-R25.md]
superseded_by:
tags: [exact, 2-adic, exchange, reduction]
statement_sha: 0abe9f09ed7b9515
---

## Statement

If there is $C$ such that every stabilizer-spanned $V$ of dimension $M$ has $a_{\max}(V)\le C\log_2M$ ([[S0132]]), then there is $\epsilon>0$ with $\chi(D^n_5)\ge n^{2+\epsilon}$ for all large $n$ ([[S0045]]).

## Description

Reduction card. Proof: apply the hypothesis to one rank-attaining span $V$ of $\mathbf 1_{\Lambda_5}$, $M=\chi(D^n_5)$; then $a_{\max}(V)\le C\log_2M\le C'M^\theta$ for any fixed $\theta<3/10$, which is the third sufficient form in [[S0111]]. Minimality is not used. Route 02 records it after Conjecture 4.9 (implies the goal via route 01, Theorem 6.2).

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` (status of S0106 in §4.3, Conjecture 4.9), `attacks/round25-exchange/01-basis-exchange.md` (Theorem 6.2, Corollary 6.3).

## History

- 2026-10-03 card created; instance of the third sufficient form of S0111.
- 2026-10-31 Takes $a_{\max}(V)\le CM^\theta$ implies the goal, S4235 clause 4(b), which stands for every $\theta<3/10$; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R25.md`): Correct. Hypothesis gives $a_{\max}(V)\le C'M^{1/4}$ on a rank-attaining span; S4235(4)(b) concludes. Minimality unused. Vacuous, since S0132 is refuted, but the implication is proved. |
- 2026-11-27 archived (ledger cleanup): [[S0132]] is refuted, so this reduction no longer bears on an open card.
