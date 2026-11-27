---
id: S0361
aliases: [S0361]
kind: proposition
title: WHC (S0066) gives chi_delta(D^n_5) > n^(2+eps) for constant delta < 1, hence the goal up to logs
status: refereed
priority: parked
date: 2026-10-03
round: attacks/round24-k5
uses: [S0001, S0004, S0040, S4233, S0041, S4431]
assumes: [S0066]
concludes: [S0023, S0046]
related: [S0046, S0059]
proofs: [attacks/round38-prove/P12-note.md]
referees: [attacks/round38-prove/referee-Q21.md]
superseded_by:
tags: [approximate, Dicke, reduction]
statement_sha: 4af7ab3de720a350
---

## Statement

If WHC ([[S0066]]) holds with some $\epsilon>0$, then $\chi_\delta(D^n_5)>n^{2+\epsilon}$ for every constant $\delta<1$ and all large $n$, hence $\chi(T^{\otimes m})=\tilde\Omega(m^{2+\epsilon})$, which gives the exact form of [[S0023]].

## Description

Reduction card, not proved to ledger standard. Route 05 of round 24 states it as Proposition 3.8 with a three-line proof from its Theorem 3.1 and Corollary 3.2 (the weighted restricted spectral frame) and the robust transfer [[S0042]]. Missing: Theorem 3.1 is rated Plausible and unrefereed in the round-24 report, and it has no card. To move this card to `proved`, card and referee Theorem 3.1 and Corollary 3.2 of route 05 and add them to `uses`.

## Evidence

`attacks/round24-k5/05-straighten.md` (Theorem 3.1, Corollary 3.2, Conjecture 3.7, Proposition 3.8); `attacks/round24-k5/REPORT.md` (Route 05 hand-back).

## History

- 2026-10-03 card created as `stated`: the source proof rests on an unrefereed theorem without a card.
- 2026-10-12 parked by the coordinator (ledger review), together with [[S0066]]: the reduction has no proof attached; unpark when one is written.
- 2026-10-31 Fixed $k=5$, so the transfer stands in S4233; card stays stated for its own reason; attacks/round36-referee/Y7-report.md.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q21.md`): Correct. S4431 at $\tau=n^{-3+2\epsilon}$ forces capture $o(1)$ for $0<\epsilon<3$, all three $T$ cases recomputed; one line in the layer makes WHC false for $\epsilon\ge3$, where the conclusion is false; S4233 display transfers.
- 2026-10-31 Proved through the frame S4431: WHC forces capture $o(1)$ for $\epsilon<3$, WHC fails on one line for $\epsilon\ge3$, transfer by S4233; see attacks/round38-prove/P12-report.md.
- 2026-11-27 Added the robust weight-five conclusion [[S0046]]. A bound at a fixed positive error also holds at smaller inverse-polynomial error, so [[S41582]] links this route to [[S41800]].
