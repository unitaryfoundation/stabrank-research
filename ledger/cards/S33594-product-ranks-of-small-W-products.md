---
id: S33594
aliases: [S33594]
kind: proposition
title: product ranks of small W products - P_0 = gamma at (3,3), (3,4), (4,4), (3,5), (3,6) and in the rows a <= 2; P_0(4,5), P_0(4,6) in {5,6}; 5 <= P_0(5,5) <= 8
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0301, S0317, S0318, S0319, S0321, S0372, S0323, S0324, S33590]
related: [S0339, S0350, S33593]
proofs: [attacks/round52-first-rungs/32-two-sided-products.md]
referees: [attacks/round52-first-rungs/37-referee-32.md]
superseded_by:
tags: [W-state, exact-values, product-class]
lean:
statement_sha: bc59428c3f785828
---

## Statement

With $P_0(a,b)$ the least number of terms of a decomposition of $W_a\otimes W_b$ into products $u\otimes v$ of stabilizer states on the two factors: $P_0(1,b)=P_0(2,b)=\lceil b/2\rceil$, $P_0(3,3)=3$, $P_0(3,4)=P_0(4,4)=4$, $P_0(3,5)=P_0(3,6)=5$, $P_0(4,5),P_0(4,6)\in\{5,6\}$, $5\le P_0(5,5)\le8$, $P_0(3,7),P_0(3,8)\le7$, $P_0(9,9)\le21$.

## Description

Line 32, Proposition 6. Upper bounds by explicit product decompositions: pairings; the $(3,3)$ identity $\frac12u\otimes u+\frac12w\otimes w-|111\rangle|111\rangle$ ([[S0318]]); pair products at $(3,4),(4,4),(4,6)$; $(3,5)$ = $(3,3)$ identity plus $(\pi_{12}+|e_3\rangle)\otimes\pi'$; $(3,6)$ = the block of [[S0319]] at $k=1,l=2$ with the point term $|111\rangle\otimes(|f_{B_1}\rangle+|f_{B_2}\rangle)$; subadditivity elsewhere. Lower bounds $P_0\ge\gamma$: by hand for $a\le2$ and $(3,3)$ ([[S0317]]), otherwise from the computation cards [[S0372]], [[S0323]], [[S0324]]. So wherever $\gamma$ is known, product terms suffice for an optimal decomposition. The basis theorem [[S33593]] is exact on the attaining decompositions at $(3,3)$, $(3,5)$, $(9,9)$ and on the pair products.

## Evidence

`attacks/round52-first-rungs/32-two-sided-products.md`, Section 1.4 (table).

## History

- 2026-11-22 created in round 52 (wave 3) by line 32.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/37-referee-32.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
