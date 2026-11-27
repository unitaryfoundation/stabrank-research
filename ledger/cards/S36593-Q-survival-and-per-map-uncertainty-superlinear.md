---
id: S36593
aliases: [S36593]
kind: question
title: Q-SK - do survival counts plus the per-map Kraft dichotomy (uncertainty on the images of survivors) force m^(1+eps) members of any configuration for W_m (x) W_m
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36590]
assumes: []
concludes: []
related: [S1125, S35902, S35783, S36591, S36592, S36594, S36595]
proofs: []
referees: []
superseded_by: S36633
tags: [second-layer, W-state, survival-count, NORM-BASED, open, round55]
lean:
statement_sha: f49617bc0503513e
---

## Statement

Let $\psi=W_m\otimes W_m$ and $\mathcal M=\mathcal M(1,3)$ as in [[S36590]]. For a multiset $T$ of stabilizer states and $\mathcal L\in\mathcal M$ with $\mathcal L\psi\ne0$ let $T_{\mathcal L}=\{s\in T:\mathcal Ls\ne0\}$ and $v(\mathcal L)$ the weighted-W-law lower bound for $\chi(\mathcal L\psi)$. Say $T$ is *admissible* if for every such $\mathcal L$: (SV) $|T_{\mathcal L}|\ge v(\mathcal L)$; and (PMK) for every cut $S$ of the uncontracted qubits and every $\rho\ge0$, with $\ell=\#\{s\in T_{\mathcal L}:r_S(\mathcal Ls)<\rho\}$ and $h=|T_{\mathcal L}|-\ell$, either $\ell\ge v(\mathcal L)$ or $\operatorname{rank}_S(\mathcal L\psi)+\sum_{s\in T_{\mathcal L},\,r_S(\mathcal Ls)<\rho}2^{r_S(\mathcal Ls)}\ge2^\rho/\mathcal B_*(h)$, $\mathcal B_*$ as in S35900. Is there $\epsilon>0$ such that every admissible $T$ has $|T|\ge m^{1+\epsilon}$ for all large $m$?

## Description

Every decomposition of $\psi$ is admissible (proof file, Lemma 4: if the high part of the image decomposition vanishes, the low survivors decompose $\mathcal L\psi$; otherwise Kraft, NORM-BASED). A yes gives [[S1125]] ([[S36595]]); configurations need not sum to $\psi$, so this is not a restatement, and it is not the support-level Q-DR (S35783). The known caps fail it: the configuration of [[S36591]] fails PMK at the row $\langle e_m|_B$ and a random balanced cut of $A$ (sketch), Bell-ladder repairs fail at maps that anti-match Bell pairs, and the look-alike decomposition of $W\otimes W-J\otimes J$ already fails (SV) ([[S36592]]). The pair decomposition is admissible with $\lceil m/2\rceil^2$ shallow terms. A no-answer needs survivable low-exponent ladders at every valid map and cut; [[S36594]] conjectures these are expensive.

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Sections 1.4 and 2.

## History

- 2026-11-22 created in round 55 by line 04.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); deprecated in favour of S36633 (referee).
