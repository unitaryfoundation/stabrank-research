---
id: S3869
aliases: [S3869]
kind: theorem
title: M-free multiplicity-Kraft bound on peeled slices of a cell hull
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S2621, S3760, S3868, S4090]
related: [S2984, S2484]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-51, attacks/round35-repair/W2-E-note.md]
referees: [attacks/round37-referee/referee-R12.md]
superseded_by:
tags: [project-b, multiplicity-kraft, m-free]
statement_sha: 685e0e5565fb9cd4
---

## Statement

In the setting of [[S3868]], let $d_J:=\dim F_J$, $m:=|T|$, $\mathcal R:=\mathcal I\setminus\{l_1',\dots,l_r'\}$, $\omega:=|F_J\cap\Omega_T^\circ|/2^{d_J}$, $\Sigma:=\sum_{l'\in\mathcal R,\ F_J\cap A_{l'}\ne\emptyset}2^{-\mathrm{codim}_{F_J}(F_J\cap A_{l'})}$ and $\beta:=2^{-d_J}|\bigcup_{l'\in\mathcal R}(F_J\cap A_{l'})|$. Let $\mu\ge1$ with $F_J\cap\mathrm{Ov}_{m+\mu+1}(H)=\emptyset$. Then $\beta\le\Sigma\le\mu\beta\le\mu(1-\omega)$, and for every integer $c\ge0$ at most $\mu2^c(1-\omega)<\mu2^c$ flats $l'\in\mathcal R$ meet $F_J$ in codimension $\le c$. If moreover $F_J\cap U_{\le T_*}=\emptyset$ and $D\ge\deg_{\mathbb F_2}(P_T^{\ne0}|_{F_J})$, then $\beta\ge2^{-D}-\omega\ge2^{-D}-D_k(d_J)/2^{d_J}$.

## Description

Successor of S2984(2), and the sealed caps: $\mu=1$, $c=2$ gives at most $3$; $\mu=2$, $c=2$ gives at most $7$. These caps are what S2985(3)(c) cites. No bound depends on $M$ or $n$.

What changed. The third option for $\gamma$ is gone (S3868). The upper bounds need no pruning of $U_{\le T_*}$, as in route Theorem 5.1(1); only the lower bound on $\beta$ does.

Proof. For $x\in F_J$ let $N(x)$ count the $l'\in\mathcal R$ with $x\in A_{l'}$. Then $N(x)\le\mu$, because $x$ also lies in the $m$ flats of $T$ and $F_J\cap\mathrm{Ov}_{m+\mu+1}(H)=\emptyset$. Averaging $N$ gives $\Sigma$, so $\beta\le\Sigma\le\mu\beta$. Points of $\Omega_T^\circ$ lie in no external flat, so $\beta\le1-\omega$. Each flat counted in the cap contributes at least $2^{-c}$ to $\Sigma$, and $\omega>0$ since $x_0\in F_J$. Lower bound: $F_J$ misses $A_{l_j'}$ and every flat outside $\mathcal I$, so by [[S2621]](1) a support point of $P_T^{\ne0}|_{F_J}$ lies in $F_J\cap\Omega_T^\circ$ or in the union defining $\beta$. Since $P_T^{\ne0}(x_0)=1$, [[S2620]](3) gives $2^{d_J-D}\le2^{d_J}(\omega+\beta)$, and $2^{d_J}\omega\le D_k(d_J)$ by [[S2420]](1).

Route Theorem 5.1(2) (the low-codimension cut-rank bound) was never carded and no card uses it. No successor.

## Evidence

W2-E-note section 4. Route 35 Theorem 5.1(1), proof line 299.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2984(2).
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1), which stands; re-pointed to S4090.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R12.md`): Minor. Every clause is proved by the $N(x)$ count. Slip: $\mathrm{Ov}$ is not defined in the setting chain and $\mu$ is not said to be an integer; repaired by S3766's index count, $\mu\in\mathbb Z$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
