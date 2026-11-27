---
id: S3868
aliases: [S3868]
kind: lemma
title: point-anchored hyperplane peeling inside a cell hull
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3760, S4156]
related: [S2984, S3869]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-51, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round36-referee/referee-N93.md]
superseded_by:
tags: [project-b, hyperplane-peeling, point-anchored]
statement_sha: b7debbdf6f408226
---

## Statement

In the setting of [[S3760]], let $T$ be active, $x_0\in E\subseteq\Omega_T^\circ$, $F:=\mathrm{aff}_{\mathbb F_2}(E)$, $d:=\dim F$, and let $l_1',\dots,l_r'\in\mathcal I:=\{l'\in H\setminus T:F\cap A_{l'}\ne\emptyset\}$ be distinct. For each $j$ let $\gamma_j:F\to\mathbb F_2$ be an affine form with $\gamma_j(x_0)=0$ and $\gamma_j\equiv1$ on $F\cap A_{l_j'}$. Put $F_J:=\{x\in F:\gamma_1(x)=\dots=\gamma_r(x)=0\}$. Then $x_0\in F_J$, $\dim F_J\ge d-r$, $F_J\cap A_{l_j'}=\emptyset$ for all $j$, $P_T^{\ne0}(x_0)=1$, and for every $l'\in\mathcal I\setminus\{l_1',\dots,l_r'\}$ with $F_J\cap A_{l'}\ne\emptyset$, writing $c_{l'}:=\mathrm{codim}_F(F\cap A_{l'})$,
$$\max(1,\ c_{l'}-r)\ \le\ \mathrm{codim}_{F_J}(F_J\cap A_{l'})\ \le\ c_{l'}.$$

## Description

Successor of S2984(1) with the false option deleted.

What was wrong. S2984(1) allows $\gamma=\alpha_{l',1}\oplus\alpha_{l',2}$, where $\alpha_{l',1},\alpha_{l',2}$ are the two forms with value $1$ on the envelope. That form vanishes on the envelope, so $F_J\supseteq F\cap A_{l'}\ne\emptyset$, against the claimed $F_J\cap A_{l'}=\emptyset$, for every puncture (R11).

Existence of the forms. With $x_0$ as origin, $F\cap A_{l'}=v+W$ with $v\notin W$, since $x_0\notin A_{l'}$. By [[S2842]](2), $c_{l'}\ge2$, so the functionals on $\mathrm{dir}(F)/W$ with value $1$ at $\bar v$ form a coset of dimension $c_{l'}-1\ge1$: at least two forms exist, any two distinct ones are independent, and their sum is the excluded option.

Proof. $\gamma_j$ takes value $1$ on $F\cap A_{l_j'}$, so $F_J$ misses it. $x_0\in F_J$ by the anchor condition, and $P_T^{\ne0}(x_0)=1$ by [[S2621]](1). Codimension: $x_0\in F_J\setminus A_{l'}$ gives $\ge1$; $\dim(F_J\cap A_{l'})\le d-c_{l'}$ and $\dim F_J\ge d-r$ give $\ge c_{l'}-r$; intersecting two flats that meet gives $\le c_{l'}$.

Restoration on the sub-hull: $\mathrm{aff}_{\mathbb F_2}(F_J\cap\Omega_T^\circ)$ has codimension $\ge2$ for every external flat it meets, by [[S2842]](2) applied to $E'=F_J\cap\Omega_T^\circ$. It is not repeated in the Statement. The route's forms $\alpha_{l'}$ with $\alpha_{l'}(x_0)=1$ are the same forms with $1$ added.

## Evidence

W2-E-note section 4. Route 35 Theorem 5.1(1), which uses one form per line.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2984(1).
- 2026-10-30 Uses S2842(2) on off-layer subsets of a cell, which S4156(2) covers as written; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N93.md`): Correct. Each clause follows from flat geometry, $x_0\notin A_{l'}$, and S2621(1) at $x_0$; codimension bounds checked directly. Existence of the forms is not sealed but also holds. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
