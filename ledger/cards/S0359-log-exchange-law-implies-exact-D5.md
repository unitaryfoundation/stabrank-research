---
id: S0359
aliases: [S0359]
kind: theorem
title: the universal exchange law in log form (S0157) gives chi(D^n_5) = Omega((n/log n)^5)
status: refereed
priority: archived
date: 2026-10-03
round: attacks/round25-exchange
uses: [S0001, S0004, S0100, S0150, S0151, S4211]
assumes: [S0157]
concludes: [S0045]
related: [S0156, S0358]
proofs: [attacks/round25-exchange/03-compression.md]
referees: [attacks/round37-referee/referee-R24.md]
superseded_by:
tags: [exact, 2-adic, exchange, reduction]
statement_sha: 2e22c6997a875edb
---

## Statement

If there is $C$ with $e^{\min}(t)\le C(1+\log_2\chi(t))$ for every integral $t$ ([[S0157]]), then $\chi(D^n_5)=\Omega((n/\log n)^5)$; in particular $\chi(D^n_5)\ge n^{2+\epsilon}$ for every $\epsilon<3$ and all large $n$ ([[S0045]]).

## Description

Reduction card. Proof: a totally deep exchange-stable rank-attaining decomposition of $t^\ast$ on a web $W$ has depth $e^{\min}(t^\ast)$ ([[S0151]]) and $|W|=\chi(t^\ast)$, so the hypothesis gives (E$^\ast_f$) with $f(m)=C\log_2m+C$, and the log clause of [[S0155]] applies. Route 03, Remark 3.8, Proposition 4.1(3), and the sentence after Conjecture 4.4.

## Evidence

`attacks/round25-exchange/03-compression.md` (Remark 3.8, Proposition 4.1, Conjecture 4.4).

## History

- 2026-10-03 card created; instance of the log clause of S0155.
- 2026-10-31 Edge S0155 re-pointed to S4211: only the log clause is used, at $f\ge0$; see attacks/round36-referee/Y5-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R24.md`): Correct. Hypothesis gives (E$^\ast_f$) through S0151, then S4211 log clause; also direct from S4170(4) at one decomposition. True implication; its hypothesis is false by S0665. |
- 2026-11-27 archived (ledger cleanup): [[S0157]] is refuted, so this reduction no longer bears on an open card.
