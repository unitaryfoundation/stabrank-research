---
id: S4014
aliases: [S4014]
kind: theorem
title: Punctures of the layer-cell hull have codimension at least 2 and a dual flat of separating hyperplanes
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3800, S4010]
assumes: []
concludes: []
related: [S3201, S2842, S2801]
proofs: [attacks/round35-repair/W2-L-note.md#s4014, attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md#thm-21]
referees: [attacks/round36-referee/referee-N71.md]
superseded_by:
tags: [round35, layer-cell-hull, codimension-2, dual-cone, separating-hyperplane]
lean:
statement_sha: 224e2bf2dec8eab4
---

## Statement

In the setting of [[S4010]], let $T\subseteq H$, $x_0\in\Omega_T^\circ$, $V_*:=\mathrm{dir}(F_*(T))$, and let $l\in[M]\setminus T$ have $B^*_l:=F_*(T)\cap A_l\ne\emptyset$, $c^*_l:=\mathrm{codim}_{F_*(T)}(B^*_l)$. Then $c^*_l\ge2$, and the set of $\alpha\in V_*^*$ with $(x_0+\ker\alpha)\cap B^*_l=\emptyset$ is an affine subspace of $V_*^*$ of dimension $c^*_l-1$, so it has $2^{c^*_l-1}\ge2$ elements.

## Description

Route 46 Theorem 2.1(1), clause 1 of S3201 with the undefined index set $\mathcal L^*_{\mathrm{act}}(T)$ replaced by $[M]\setminus T$. R19 found this clause correct; the card exists because S3201 is refuted on its clauses 2 and 4. Any family of punctures whose dual flats share a point is removed by one hyperplane through $x_0$.

## Evidence

`attacks/round35-repair/W2-L-note.md`, section S4014; `attacks/round35-repair/referee-R19.md`, S3201.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3201 clause 1.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N71.md`): Correct. $\Omega_T^\circ$ misses every $A_l$, $l\notin T$, so S3800 gives $c^*_l\ge2$. The set is $\{\alpha\in W_l^\perp:\alpha(v_l)=1\}$; $\alpha=0$ is excluded automatically. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
