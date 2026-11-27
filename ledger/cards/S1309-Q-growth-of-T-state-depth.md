---
id: S1309
aliases: [S1309]
kind: question
title: growth of e_min_pi(t_n) - bounded, logarithmic in chi(T^n), or linear in n?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S1300, S1303, S1304, S1305, S1308]
assumes: []
concludes: []
related: [S0157, S0426, S0620, S1307]
proofs: []
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [open, 2-adic, T-state, exchange]
lean:
statement_sha: d51478038d18f724
---

## Statement

Determine the growth of $e^{\min}_\pi(t_n)$ ([[S1300]]). Specifically: is $\sup_ne^{\min}_\pi(t_n)<\infty$? Is $e^{\min}_\pi(t_n)=O(\log\chi(T^{\otimes n}))$? Is $e^{\min}_\pi(t_n)\to\infty$?

## Description

Known: $e^{\min}_\pi(t_n)=0,0,3,0$ for $n=1,2,3,4$ (complete lists, [[S1305]]); $\le2$ for $n=5,6$ on all stored rank-attaining spans ([[S1304]]); rank-$9$ spans of $T^{\otimes7}$ have $5$, but $\chi(T^{\otimes7})$ is not known to be $9$. No lower bound beyond $0$ is known for any $n\ge4$ other than through complete lists. Upper bounds along the QPG recursion: $\le n/2+O(1)$ at dimension $3^{n/4}$, logarithmic in the rank ([[S1308]]); full-support decompositions are forced to depth $\ge n$ ([[S1303]], demo D), so rank-attaining spans with only large pieces would be deep. The question matters for any route that works on $T^{\otimes n}$ directly: [[S1307]] shows the round-24 closure mechanism forces no depth for $t_n$, so a direct route would need a different depth-forcing principle, and the data say there is little depth to force. A bounded answer would mean that the 2-adic exchange route can only ever see $T^{\otimes n}$ through its layers ([[S1302]]).

## Evidence

`attacks/round29-depth/35-tstate-depth.md` Sections 2, 4, 5.

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 checked by round 29 route 48 (`attacks/round29-depth/48-referee-35.md`): the Description's known values agree with the refereed S1304 to S1306 and S1308. A question, so status stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
