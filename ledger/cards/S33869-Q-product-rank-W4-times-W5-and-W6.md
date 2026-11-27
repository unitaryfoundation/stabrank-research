---
id: S33869
aliases: [S33869]
kind: question
title: is P_0(4,5) = P_0(4,6) = 6 (product rank of W_4 (x) W_5 and W_4 (x) W_6)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33590]
related: [S0339, S33594, S33866, S33870]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, product-class, exact-values]
lean:
statement_sha: 5c26048ab75561c5
---

## Statement

With $P_0(a,b)$ the least number of products of stabilizer states on $a$ and $b$ qubits whose span contains $W_a\otimes W_b$ ([[S33590]]): is $P_0(4,5)=6$ and $P_0(4,6)=6$?

## Description

Line 41. Known: $5\le P_0(4,5)\le6$ and $5\le P_0(4,6)\le6$ ([[S33866]], by hand). These are the first undecided product cells of [[S33594]]. A yes at $(4,6)$ is [[S0339]] ($\gamma\ge ab/4$) in the product class at the smallest open cell with $a\ge4$. A no at $(4,6)$, i.e. $P_0(4,6)=5$, would give $\lambda_0(4)\le\frac56<1$ by subadditivity and $\gamma(4,6)\le5<6$, refuting S0339 itself. A no at $(4,5)$ would only give $\lambda_0(4)\le1$. By [[S33866]] (b), a $5$-term decomposition needs a configuration that [[S33867]] restricts to the case [[S33868]]. A no answer to S33868 gives a yes here ([[S33870]]).

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Section 1.4.

## History

- 2026-11-22 created in round 52 (wave 4) by line 41.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). answered by S34161 (yes).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
