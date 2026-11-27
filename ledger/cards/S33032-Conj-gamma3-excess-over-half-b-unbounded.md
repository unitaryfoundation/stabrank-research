---
id: S33032
aliases: [S33032]
kind: conjecture
title: gamma(3,b) - b/2 tends to infinity (weakest form of R1)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0350]
related: [S32804, S32866, S0366, S0320, S33031]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound, layer-constant]
lean:
statement_sha: 9e8852768ca570e1
---

## Statement

$\gamma(3,b)-\frac b2\to\infty$ as $b\to\infty$, where $\gamma(3,b)=\chi(W_3\otimes W_b)$ ([[S0301]]).

## Description

The unbounded-excess form of R1 ([[S32804]]); R1 implies it. By the telescoping of [[S0366]], $\gamma(3,2k)=k+1+\#\{2\le j\le k:\gamma(3,2j)-\gamma(3,2j-2)=2\}$, so along even $b$ the statement says that infinitely many differences equal $2$ (R1 says a positive density of them do). It implies [[S32866]] through [[S0320]]. Known: $\gamma(3,b)\ge\lceil b/2\rceil+1$ ([[S0317]]). Follows from the bounded-excess $W$-stability conjecture [[S32865]] by [[S33031]].

## Evidence

`attacks/round52-first-rungs/10-reduction-and-pure-case.md`, Section 1.3.

## History

- 2026-11-21 created in round 52 (wave 2) by line 10.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
