---
id: S0211
aliases: [S0211]
kind: question
title: is chi(D^n_5) < chi(D^(n-1)_5) + chi(D^(n-1)_4) for all large n?
status: stated
priority: parked
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0004, S4225]
related: [S0018, S0045]
proofs: []
referees: []
superseded_by:
tags: [exact, Dicke, open]
statement_sha: a8c79e9682ead45e
---

## Statement

Is $\chi(D^n_5)<\chi(D^{n-1}_5)+\chi(D^{n-1}_4)$ for all sufficiently large $n$? Equivalently ([[S0210]]): does no rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ have $Z_i$-invariant span?

## Description

Subadditivity $\chi(D^n_5)\le\chi(D^{n-1}_5)+\chi(D^{n-1}_4)$ is the trivial lift $t=\Pi_{+Z_i}t+\Pi_{-Z_i}t$. Strictness would follow from $\chi(D^n_5)-\chi(D^{n-1}_5)<\chi(D^{n-1}_4)$, e.g. from a typical increment $O(\chi(D^n_5)/n)$ against $\chi(D^{n-1}_4)\gg\chi(D^n_5)/n$. Ground truth at $k=3$: $\chi(D^7_3)=3<\chi(D^6_3)+\chi(D^6_2)$ since $\chi(D^6_2)\ge2$. No implication to or from [[S0045]] is known.

## Evidence

`attacks/round25-exchange/06-projections.md` Q 6.2.

## History

- 2026-10-02 created in round 25 by agent 06.
- 2026-10-05 claimed by round 26 route 03 (`attacks/round26-towers/00-brief.md`).
- 2026-10-12 coordinator (ledger review): the round-26 claim lapsed (no route has worked on it since 2026-10-06); status reset to stated.
- 2026-10-31 Edge S0210 re-pointed to S4225: the question uses only the $Z_i$ part, which is unchanged; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
