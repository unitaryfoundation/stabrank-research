---
id: S0131
aliases: [S0131]
kind: conjecture
title: Conj: rigid spans are logarithmically shallow, a_max(V) <= 2 log2 dim V
status: stated
priority: parked
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0100, S0120]
related: [S0106, S0125, S0126, S0129, S0132, S2107, S2160, S2161, S2162, S2221]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, rigid, open]
statement_sha: 554a899a03ae67d1
---

## Statement

For every rigid stabilizer-spanned $V$ ([[S0120]]) of dimension $M$: $a_{\max}(V)\le2\log_2M$, with equality for the sieve tower [[S0125]].

## Description

"Rigid $\Rightarrow$ shallow" in the only form compatible with the towers. Evidence: sharp at $M=2$ ([[S0110]], [[S0122]]); $M=3$ on one flat gives $\le3$ ([[S0135]]); the separation lemma [[S0126]] forces the unit level of a deep web to be pointwise determined by the rest; the only known super-logarithmic mechanism (halving chains) is never rigid ([[S0129]]); towers cannot beat the base ratio ([[S0124]]). Not proved: a proof must bound the Smith exponent of realised thin phase patterns ([[S0135]]). This conjecture does **not** by itself touch the goal [[S0045]], because rank-attaining spans of $\mathbf 1_{\Lambda_5}$ need not be rigid; the general form is [[S0132]].

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Conj 4.8 and §4.

## History

- 2026-10-02 created in round 25 by agent 02.
- 2026-10-05 claimed by round 26 route 04 (`attacks/round26-towers/00-brief.md`).
- 2026-10-12 coordinator (ledger review): the round-26 claim lapsed (no route has worked on it since 2026-10-06); status reset to stated. Still open: the two-strand chains of [[S0663]] that refute [[S0426]] are not rigid, since they carry $|\Sigma(V)|=6L>4L+2=\dim V$ stabilizer rays for $L\ge2$ ([[S0641]]).
- 2026-10-14 round 30 route 25 (`attacks/round30-structure/25-single-flat-thin-cells.md`, [[S2160]], [[S2161]], [[S2162]]): proved unconditionally for all $5$-dimensional $\mu_4$ single-flat spans ($a_{\max}(V)\le 4<2\log_2 5$, [[S2161]]) and all $6$-dimensional real single-flat spans ($a_{\max}(V)\le 4<2\log_2 6$, [[S2162]]), and proved $a_{\max}(V)\le 6=2\lceil\log_2 7\rceil$ for all $7$-dimensional real single-flat spans ([[S2162]]).
- 2026-10-15 progress in round 30 route 28 (attacks/round30-structure/28-referee25-general-mu-cells.md Section 2.2, S2221): proved a_max(V) <= 6 = 2 log_2 8 for all real single-flat stabilizer spans of dimension M = 8 (settling real S0131 for all M <= 8).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
