---
id: S4583
aliases: [S4583]
kind: question
title: Q - is there a (10,m,16) map with m at most 24
status: stated
priority: parked
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4570, S4577]
assumes: []
concludes: []
related: [S0039, S4532, S4574]
proofs: []
referees: []
superseded_by:
tags: [question, full-support, delta-0]
lean:
statement_sha: acf34c3105cc00f5
---

## Statement

Is there an $(h,m,k)$ map of S4570 with $(h,k)=(10,16)$ and $m\le24$?

## Description

S4570 forces $m\ge22$. Since $m\ne2k$, such a map gives a decomposition of $\delta_0$ on 10 bits with $s=m+1\le25$ phases, of exponent $10/\log_225>2.153$, against $6/\log_27>2.137$ from S4532. This is the first open constant-weight case that would improve that exponent. S4577 caps the whole class below $2.22$. The route of S4574 applies: classify $(8,m-1,16)$ maps, then $(6,m-2,16)$ maps.

## Evidence

`attacks/round40-conditioning/M04-report.md`, Section 7.

## History

- 2026-10-31 created in round 40 by the coordinator from the next step of line M04.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
