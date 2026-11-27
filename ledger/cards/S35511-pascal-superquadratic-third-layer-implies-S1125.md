---
id: S35511
aliases: [S35511]
kind: proposition
title: Pascal cap - chi(D^n_3) <= 1 + (n-3) chi(D^(n-1)_2), so a superquadratic third layer forces the superlinear second layer S1125
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0314]
assumes: []
concludes: []
related: [S1125, S0622, S33281, S35349, S35506, S0211]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [Dicke, third-layer, second-layer, upper-bound, ladder]
lean:
statement_sha: 2d9e45b99685e37c
---

## Statement

For every $n\ge4$, $\chi(D^n_3)\le1+(n-3)\,\chi(D^{n-1}_2)$. Consequently, if there is $\epsilon>0$ with $\chi(D^n_3)\ge n^{2+\epsilon}$ for all large $n$, then $\chi(D^m_2)\ge m^{1+\epsilon}$ for all large $m$.

## Description

Proof: $\delta_{n,3}=\delta_{n-1,3}\otimes|0\rangle+\delta_{n-1,2}\otimes|1\rangle$ gives Pascal subadditivity $\chi(D^n_3)\le\chi(D^{n-1}_3)+\chi(D^{n-1}_2)$; iterate down to $\chi(D^3_3)=1$ and use slice monotonicity $\chi(D^m_2)\le\chi(D^{n-1}_2)$ for $m\le n-1$ ([[S0314]]). Then $\chi(D^{n-1}_2)\ge(n^{2+\epsilon}-1)/(n-3)\ge n^{1+\epsilon}$.

Meaning for the ladder: a lower bound $\chi(D^n_3)\ge n^{1+\delta}$ avoids the layer-2 wall exactly when $\delta\le1$. Bounds above quadratic at layer 3 (in particular [[S0622]] at $k=3$, and [[S35211]] through [[S35349]]) pass through [[S1125]]; superlinear bounds up to quadratic, such as [[S33281]] or [[S35506]] with $\theta\le\frac12$, are consistent with $\chi(D^n_2)=O(n)$. Duplicate check: Pascal subadditivity itself is standard (compare [[S0211]]); the consequence for S1125 is what is recorded here.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.7 (Remark).

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
