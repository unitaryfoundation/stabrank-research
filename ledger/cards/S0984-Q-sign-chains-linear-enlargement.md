---
id: S0984
aliases: [S0984]
kind: question
title: Q - does every sign chain have L_V inside L_S(V') with dim V' linear in M (times n)?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0562, S0100]
related: [S0983, S0982, S0826, S0827, S0981]
proofs: []
referees: [attacks/round29-depth/32-referee-19.md]
superseded_by:
tags: [question, chain, enlargement, round29]
statement_sha: e55b88b37b7dec7a
---

## Statement

Is there $C$ such that for every sign chain ([[S0562]]) with $M$ pieces on $n$ qubits, $L_V\subseteq L_S(V')$ for some stabilizer-spanned $V'\supseteq V$ with $\dim V'\le CMn$?

## Description

Route 11's quantitative form of its Conjecture B3.5. Known: $\dim V'\le(nM)^3$ always ([[S0983]]), $M+1$ for two-strand chains ([[S0826]]), $|\mathcal A|\le1.82M$ on all computed one-strand chains ([[S0827]]). The atom closure alone cannot give a linear bound ([[S0982]]: about $(M/3)^3$ atoms), so a positive answer needs a smaller $V'$ than $V^{\rm at}$. No consequence for [[S0828]], which allows polynomial dimension.

## Evidence

`attacks/round29-depth/19-integral-rank.md` Question 3.6.

## History

- 2026-10-10 created in round 29 by route 19.
- 2026-10-10 checked by round 29 route 32 (`attacks/round29-depth/32-referee-19.md`). The question is well posed and is exactly the linear form of route 11's B3.5 (Computed B3.4). It is not refuted by [[S0981]] (dimension $M+1$ suffices there) nor by [[S0982]] (that bound concerns $V^{\rm at}$ only). `priority: normal` changed to `normal`. Stays stated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
