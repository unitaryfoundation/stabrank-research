---
id: S33094
aliases: [S33094]
kind: theorem
title: superadditivity up to one when one block has at most six qubits; chi(D^10_2) >= chi(D^7_2) + 1 closes the cell (3,7); chi(D^(a+b)_2) >= chi(D^a_2) + floor(b/3)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0314, S0371, S33093]
related: [S32873, S32874, S32860, S33091]
proofs: [attacks/round52-first-rungs/12-superadditivity.md]
referees: [attacks/round52-first-rungs/21-referee-12.md]
superseded_by:
tags: [Dicke, second-layer, lower-bound, superadditivity, exact-values]
lean:
statement_sha: 7b3c48cb7ff46f0a
---

## Statement

For all $a,b\ge0$, $\chi(D^{a+b}_2)\ge\chi(D^a_2)+\lfloor b/3\rfloor$ (with $\chi(D^0_2)=\chi(D^1_2)=0$). Consequently $\chi(D^{a+b}_2)\ge\chi(D^a_2)+\chi(D^b_2)-1$ for all $a\ge1$ and $1\le b\le6$; in particular $\chi(D^{10}_2)\ge\chi(D^7_2)+1$.

## Description

Iterate [[S33093]] $\lfloor b/3\rfloor$ times and use monotonicity [[S0314]]; for $b\le6$ compare $\lfloor b/3\rfloor=0,0,1,1,1,2$ with $\chi(D^b_2)-1=-1,0,1,1,1,2$ ([[S0371]]). The cell $(3,7)$ was the only cell with $a+b\le10$ left open in the small-cell check of [[S32873]] (open exactly when $\chi(D^7_2)=6$); it is now closed, and the inequality of [[S32873]] holds at every cell with $\min(a,b)\le6$, so the conjecture is open exactly on its stated range $a,b\ge7$, first at $(7,7)$ (which needs $\chi(D^{14}_2)\ge2\chi(D^7_2)-1$, at least $9$ if $\chi(D^7_2)\ge5$ as in [[S0328]]; known $\chi(D^{14}_2)\ge8$, [[S32860]]). Gains transport only with loss: $\chi(D^m_2)\ge\frac m2+t$ gives $\chi(D^{m+3k}_2)\ge\frac{m+3k}2+t-\frac k2$; so this does not give the dichotomy of [[S32874]].

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.5 (Corollary 4).

## History

- 2026-11-21 created in round 52 (wave 2) by line 12.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/21-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
