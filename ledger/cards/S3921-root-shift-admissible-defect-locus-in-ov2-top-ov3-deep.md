---
id: S3921
aliases: [S3921]
kind: theorem
title: Component root shift is admissible and every admissible defect locus lies in Ov2(H_top) and Ov3(H_deep)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2400, S3920]
assumes: []
concludes: []
related: [S3080, S2643, S2666, S2669]
proofs: [attacks/round35-repair/W2-H-note.md#sec-1, attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md#thm-11]
referees: [attacks/round36-referee/referee-N20.md]
superseded_by:
tags: [shifted-cutoff, component-collapse, defect-locus, successor]
lean:
statement_sha: 74be2b6bcc43324d
---

## Statement

In the setting of S3920:

1. Let $G_2$ be the deep 2-cell graph of S2342(3). Every component of $G_2$ containing a piece of $H_{\mathrm{top}}$ lies in $H_{\mathrm{top}}$. Choosing a root $l_0$ in each such component $\mathcal K$ and setting $d_l:=c_{l_0}$ for $l\in\mathcal K$, $d_l:=0$ for $l\in H\setminus H_{\mathrm{top}}$, defines an admissible shift.
2. Every admissible shift $d$ satisfies $\mathcal E(d)\subseteq\big(\mathrm{Ov}_2(H_{\mathrm{top}})\cap\mathrm{Ov}_3(H_{\mathrm{deep}})\big)\setminus U_{\le T_*}$.

## Description

Successor of the web part of S3080, stating route 40 Theorem 1.1(1). S3080 is refuted on other clauses; see S3922.

What was wrong. The sealed S3080 never constructs a web: its clause 1 is an expansion of $|\sum_lg_l|^2$, true and unused. The route's web lives in Theorem 1.1, which needs a dimension cutoff and the low pieces. Here the construction is explicit, and part 2 holds for every admissible shift, so the shifts of S3085, S3086 (sign reversed) are covered too.

Proof of 2. If $\Delta_d(x)\ne0$ at $x\notin U_{\le T_*}$, some piece of $J(x)$ lies in $H_{\mathrm{top}}$. By S2400(1) the deepest pieces of $J(x)$ are even in number, so $|J(x)\cap H_{\mathrm{top}}|\ge2$. If $|J(x)|=2$, then S2342(2) gives $\tau_{l'}(x)=-\tau_l(x)$ and condition (c) gives $\Delta_d(x)=0$.

The route's exclusion list follows: this inclusion, S2400(1), S2401(1) for equi-shell 3-cells, S2682(2) for $\delta\ge3$ cells on leaders with $c_{l_1}-c_{l_2}\in\varpi^{-e_{\mathrm{cut}}}R$.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 1. Route Theorem 1.1(1)-(2).

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3080 (web and defect locus).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N20.md`): Correct. Components have constant depth (S2342(2)); (a)-(c) follow from S2342(3); clause 2 follows from S2400(1) parity and 2-cell cancellation. Every step redone. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
