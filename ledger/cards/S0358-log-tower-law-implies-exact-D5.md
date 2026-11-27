---
id: S0358
aliases: [S0358]
kind: theorem
title: the logarithmic tower law (S0171) gives chi(D^n_5) = Omega((n/log n)^5)
status: refereed
priority: archived
date: 2026-10-03
round: attacks/round25-exchange
uses: [S0001, S0004, S0041, S0357]
assumes: [S0171]
concludes: [S0045]
related: [S0056, S0172]
proofs: [attacks/round25-exchange/04-F2-dependence.md, attacks/round24-k5/10-exact.md]
referees: [attacks/round37-referee/referee-R24.md]
superseded_by:
tags: [exact, 2-adic, Dicke, reduction]
statement_sha: b68d15cdd5ce8e49
---

## Statement

If every rank-attaining exact decomposition of an integral vector with $M$ terms and 2-adic depth $e\ge1$ has $e\le2\log_2M$ (the weaker bound in [[S0171]]), then $\chi(D^n_5)=\Omega((n/\log n)^5)$; in particular $\chi(D^n_5)\ge n^{2+\epsilon}$ for every $\epsilon<3$ and all large $n$ ([[S0045]]).

## Description

Reduction card. Proof: apply the hypothesis to rank-attaining decompositions of $\mathbf 1_{\Lambda_5}$; the high-piece depth is at most the depth, so the log form of [[S0357]] applies. Recorded as prose in [[S0171]] and in route 04 (Conjecture 3.9a) before this card.

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` (Conjecture 3.9a and the sentence after it), `attacks/round24-k5/10-exact.md` (Proposition 10.7b, log form).

## History

- 2026-10-03 card created; instance of the log form of S0357.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R24.md`): Correct. Hypothesis bounds $e_H(T)\le e\le2\log_2M$ for $\mathbf 1_{\Lambda_5}$, the case $e=0$ being trivial; S0357 log form applies. True implication; its hypothesis is false by S0383. |
- 2026-11-27 archived (ledger cleanup): [[S0171]] is refuted, so this reduction no longer bears on an open card.
