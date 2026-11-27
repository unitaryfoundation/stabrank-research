---
id: S3802
aliases: [S3802]
kind: lemma
title: multiplicity-Kraft identity on a subflat of a realised cell flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2100]
assumes: []
concludes: []
related: [S2484, S2801, S2944, S3803]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round36-referee/referee-N80.md]
superseded_by:
tags: [cells, kraft-sum-rule, multiplicity, round35]
lean:
statement_sha: dc04c34e4c70c33f
---

## Statement

In the notation of [[S2100]], let $T$ be realised, $B_l:=A_T\cap A_l$ for $l\notin T$, and let $F\subseteq A_T$ be an affine subflat with $F\cap\Omega_T\ne\emptyset$. Then
$$\sum_{l\notin T:\ B_l\cap F\ne\emptyset}2^{-\mathrm{codim}_F(B_l\cap F)}=\frac1{|F|}\sum_{x\in F\setminus\Omega_T}\big(|T(x)|-|T|\big).$$

## Description

First sentence of [[S2484]](2), true as sealed; the fault of that clause lies in its strict inequalities, see [[S3803]].

Proof. For $x\in F$, $T\subseteq T(x)$ and $\sum_{l\notin T}\mathbf 1_{B_l\cap F}(x)=|T(x)|-|T|$, which vanishes on $F\cap\Omega_T$. Sum over $x\in F$ and divide by $|F|$, using $|B_l\cap F|/|F|=2^{-\mathrm{codim}_F(B_l\cap F)}$. The hypothesis $F\cap\Omega_T\ne\emptyset$ gives $\mathrm{codim}_F(B_l\cap F)\ge1$ for the active $l$.

It applies verbatim to a cell of any sub-family of $B$, for instance to $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ as the cell of $H_{\mathrm{deep}}\cup L$.

## Evidence

- `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Theorem 4.1(2) and its proof.

## History

- 2026-10-30 created in round 35 by agent W2-B as a successor of S2484, clause 2.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N80.md`): Correct. Double count of $\sum_{l\notin T}\mathbf 1_{B_l\cap F}$ over $F$, as route Theorem 4.1(2). The hypothesis $F\cap\Omega_T\ne\emptyset$ is not even needed for the identity. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
