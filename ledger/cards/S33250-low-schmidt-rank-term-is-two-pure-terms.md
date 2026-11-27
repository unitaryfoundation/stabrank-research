---
id: S33250
aliases: [S33250]
kind: lemma
title: every term of D(3,b) of Schmidt rank at most 2 across L|R is a combination of two Schmidt-rank-4 terms of D(3,b) (b >= 3); so pi(b) <= |T| + |T minus T_4|
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0326, S32800, S32803]
related: [S32801, S32807, S32940]
proofs: [attacks/round52-first-rungs/14-pure-case-adversary.md]
referees: [attacks/round52-first-rungs/28-referee-14.md]
superseded_by:
tags: [W-state, structure, entangled-terms]
lean:
statement_sha: 492ab108fad95ef2
---

## Statement

Let $b\ge3$ and $s\in\mathcal D(3,b)$ ([[S0326]]) with reduced state on the three $W_3$ qubits of rank at most $2$. Then $s=\kappa(s_1+s_2)$ for a scalar $\kappa$ and two terms $s_1,s_2\in\mathcal D(3,b)$ whose reduced states on those three qubits have rank $4$. Consequently, if $T\subseteq\mathcal D(3,b)$ decomposes $\psi_{3,b}$ and $t_4$ of its terms have rank-$4$ reduced state, then $\psi_{3,b}$ is a combination of at most $2|T|-t_4$ such rank-$4$ terms of $\mathcal D(3,b)$.

## Description

Route file Section 2.1, Lemma 1. In the operator form of [[S32940]] a term is $s=(\mathbb 1\otimes X_s)\Omega$ with $X_s=2\sum_xs_x\langle x|$. Schmidt rank 1: $X_s=2|v\rangle\langle\bar\theta|=J+JR_{\bar\theta}$ with $J$ a Clifford encoder sending $\bar\theta$ to $v$ and $R_{\bar\theta}=2\Pi_{\bar\theta}-\mathbb 1$, a two-qubit Clifford. Schmidt rank 2: $X_s=\sqrt2\,W\Pi_C$ with $C$ a $2$-dimensional code of $\mathcal O$ and $W$ a one-qubit Clifford isometry onto the code $\operatorname{ran}_R(s)$; extend $W$ to a Clifford encoder $J$ into a $4$-dimensional code of the odd sector and write $\Pi_C=\frac12(\mathbb 1\pm P')$. The extension needs a $4$-dimensional code inside the odd sector containing the given $1$- or $2$-dimensional one, which exists iff $b\ge3$. Conversely a pair $J,JP'$ sums to two product terms, so pure terms paired in this way are worth exactly two product terms.

Main use: [[S33251]] (the pure case S32940 is equivalent to R1).

## Evidence

`attacks/round52-first-rungs/14-pure-case-adversary.md`, Section 2.1 (Lemma 1 and the Remark after it). Uses the partner argument of [[S32803]] (line 01 Lemma 4, steps 4 and 5, refereed in `06-referee-01.md`, 1.7) and Lemma 1 of [[S32800]].

## History

- 2026-11-21 created in round 52 by line 14 (adversary for the pure case).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). open card S32940 moved from uses to related; refereed by attacks/round52-first-rungs/28-referee-14.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
