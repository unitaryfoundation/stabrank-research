---
id: S3803
aliases: [S3803]
kind: proposition
title: multiplicity-Kraft cap on a subflat, independent of M and n, strict below the top multiplicity
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2100, S3802]
assumes: []
concludes: []
related: [S2484, S2801, S2944]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round37-referee/referee-R10.md]
superseded_by:
tags: [cells, kraft-sum-rule, multiplicity, round35]
lean:
statement_sha: 1b39ae8ed8ac0d36
---

## Statement

In the setting of [[S3802]], suppose $\max_{x\in F}|T(x)|\le\mu$. Then
$$\sum_{l\notin T:\ B_l\cap F\ne\emptyset}2^{-\mathrm{codim}_F(B_l\cap F)}\le(\mu-|T|)\Big(1-\frac{|F\cap\Omega_T|}{|F|}\Big).$$
If moreover $|T|<\mu$, the sum is $<\mu-|T|$, and for every integer $c_*\ge1$
$$\#\{l\notin T:\ 1\le\mathrm{codim}_F(B_l\cap F)\le c_*\}<(\mu-|T|)2^{c_*}.$$

## Description

[[S2484]](2) with the hypothesis $|T|<\mu$ added to the strict bounds. As sealed they read $0<0$ when $|T|=\mu$, for example $B=\{s_1\}$, $T=\{1\}$, $F=A_1$.

Proof. Each term of the right side of [[S3802]] is at most $\mu-|T|$, and $|F\setminus\Omega_T|=|F|-|F\cap\Omega_T|$. Strictness: $F\cap\Omega_T\ne\emptyset$ makes the bracket $<1$, and $\mu-|T|>0$. The count is Markov: each counted puncture contributes at least $2^{-c_*}$ to the sum.

Note $|T|\le\mu$ is forced, since a point of $F\cap\Omega_T$ has $T(x)=T$.

## Evidence

- `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Theorem 4.1(2) and its proof.

## History

- 2026-10-30 created in round 35 by agent W2-B as a successor of S2484, clause 2.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R10.md`): Correct. Termwise bound on the identity S3802; strictness from $F\cap\Omega_T\ne\emptyset$ and $|T|<\mu$; Markov for the count. Every clause checked. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
