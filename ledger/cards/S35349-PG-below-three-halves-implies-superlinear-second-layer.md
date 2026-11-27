---
id: S35349
aliases: [S35349]
kind: theorem
title: reduction - S35211 (PG below 3/2) implies PG_2 with the same beta, chi(D^n_2) >= n^(4/3+eps), hence the milestone S1125
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S35341, S35345]
assumes: [S35211]
concludes: [S35347, S1125]
related: [S35212, S34739, S0338]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, second-layer, third-layer, reduction, ladder]
lean:
statement_sha: 353d2f070418dfaa
---

## Statement

If $N(K)\le C_0K^\beta$ for all $K\ge1$, with $N$ as in [[S35211]] and some $\beta<\frac32$, then every nonzero $g$ supported on the weight-$2$ layer satisfies $|\mathrm{supp}\,g|\le C_0\chi(g)^\beta$ (so [[S35347]] holds with the same $\beta$), and $\chi(D^n_2)\ge(\binom n2/C_0)^{1/\beta}$ for all $n\ge2$. Hence for every $\epsilon<\frac2\beta-\frac43$, $\chi(D^n_2)\ge n^{4/3+\epsilon}$ for all large $n$, and [[S1125]] holds.

## Description

$S_2(K)\le S_3(K)\le N(K)$: tensoring with $|1\rangle$ ([[S35345]](1)) and the support form ([[S35341]]). Then [[S35345]](3) at $k=2$ and $\binom n2\ge n^2/3$ for $n\ge3$; $\frac2\beta>\frac43$. So [[S35211]] is at least as hard as a $n^{4/3+\epsilon}$ lower bound for the second Dicke layer, and every proof of the goal through it passes through the milestone S1125.

Contrapositive (no refutes-field in the ledger): a family with $\chi(D^n_2)\le Cn^{4/3}$ for infinitely many $n$ refutes S35211. If $\chi(D^n_2)\le Cn$ for infinitely many $n$, then $S_2(Cn)\ge\binom n2$, so $N(K)\ge S_3(K)\ge S_2(K)\ge K^2/(3C^2)$ along $K=Cn$: this refutes PG$_3(\beta)$ for every $\beta<2$ (but not [[S34739]], which allows $\beta<3$). More generally $\chi(D^n_2)\le Cn^a$ refutes PG$_k(\beta)$ for every $k\ge2$ and $\beta<\frac2a$.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.4 (R1 and its contrapositive).

## History

- 2026-11-22 created in round 53 by line 04 (the coordinator's ladder consequence, verified).
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
