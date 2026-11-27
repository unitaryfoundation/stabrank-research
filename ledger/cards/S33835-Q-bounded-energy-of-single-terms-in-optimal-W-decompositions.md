---
id: S33835
aliases: [S33835]
kind: question
title: Q - is the energy |c_t|^2 |A_t| of each term of an optimal decomposition of W_m bounded by an absolute constant (known supremum at least 4)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33537, S33830, S33832, S33833]
proofs: []
referees: []
superseded_by:
tags: [W-state, stability, NORM-BASED, open]
lean:
statement_sha: 454a9e99e12eda88
---

## Statement

Is there an absolute constant $C_1$ such that for every $m$ and every set $S$ of $\lceil m/2\rceil$ stabilizer states with $\mathbf 1_{E_m}=\sum_{t\in S}c_tt$, each $t$ unimodular on its support $A_t$, every term satisfies $|c_t|^2|A_t|\le C_1$? Is $C_1=4$ admissible?

## Description

A local (one-coefficient) form of the excess-$0$ case of [[S33537]]: a yes gives $\sum_t|\hat c_t|^2\le\frac{C_1}2(1+\frac1m)$, and $C_1=4$ would match the limit $2$ of the 5-gadget families and, by [[S33831]], bound gadget dimension by $5$. Known values: pairings $2$, $W_4$-block terms $2$, $\mathbf 1_{O_3}$ in $W_3=\mathbf 1_{O_3}-\delta_{111}$ and the 5-gadget terms $4$, single points $1$. Under the weighted row condition of [[S33833]] with $w\equiv1$ the bound $\frac94(1-\alpha)^{-2}$ holds. A no needs terms with $|c_t|\gg2^{-d_t/2}$, i.e. heavy cancellation among their partners, which by [[S33833]] must violate the weighted row condition; one source would be an amplifying block (exported weights larger than the target weights, [[S33832]](ii)).

## Evidence

`attacks/round52-first-rungs/40-coefficient-bound-W.md`, Section 2 (Q3).

## History

- 2026-11-22 created in round 52 (wave 4) by line 40.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
