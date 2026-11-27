---
id: S33288
aliases: [S33288]
kind: theorem
title: Theorem H at every layer - stability at layer k-1 gives chi(D^n_k) >= chi(D^(n-2)_(k-1)) + min(kappa, L(2^(-w-3) - 1/(n-1))), and the gain is capped at a factor 1 + 2^(-w-3)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0314, S33287]
related: [S32868, S32870, S32865, S32869, S33289, S33291]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, layer-k, stability, barrier]
lean:
statement_sha: 338368a36792182d
---

## Statement

Let $k\ge2$, $n\ge k+2$, $\kappa\ge0$, $L\ge0$, $w\ge0$. Suppose every set $S$ of stabilizer states on $n-2$ qubits with $\delta_{n-2,k-1}=\sum_{|y|=k-1}|y\rangle\in\operatorname{span}S$ and $|S|\le\chi(D^{n-2}_{k-1})+\kappa$ contains at least $L$ states whose support has dimension $\le w$. Then
$$\chi(D^n_k)\ \ge\ \chi(D^{n-2}_{k-1})+\min\big\{\kappa,\ L\,(2^{-w-3}-\tfrac1{n-1})\big\},$$
and the hypothesis forces $L\le\chi(D^{n-2}_{k-1})$.

## Description

Lift of Theorem H of line 03 ([[S32868]], [[S32870]]) to every layer; at $k=2$ it is that theorem with $2^{-w-3}$ for $2^{-w-2}$. Proof: for an optimal $T$ with $|T|\le\chi(D^{n-2}_{k-1})+\kappa$, the restriction $x_1=1$, $x_2=0$ maps $\delta_{n,k}$ to $\delta_{n-2,k-1}$. The hypothesis gives $L$ restricted terms of dimension $\le w$, whose parents have dimension $\le w+2$; the pair cuts of [[S33287]] charge each parent at least $2^{-w-3}-\frac1{n-1}$. Cap: an optimal decomposition of $\delta_{n-2,k-1}$ is an admissible $S$, so $L\le\chi(D^{n-2}_{k-1})$.

Barrier. The cap means the theorem never gives more than $\chi(D^n_k)\ge(1+2^{-w-3})\chi(D^{n-2}_{k-1})$: a constant factor per layer, so no exponent changes. The same holds for any argument that extracts special terms from a hypothesis on the lower layer and charges them by a map family. Above layer 2, $W$-stability ([[S32865]], [[S32869]]) enters only through layer 2, since its hypothesis is about sets of size about $\frac m2$. The layer-2 instance is [[S33289]], which gives the slope gap [[S33290]] ([[S33291]]).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.6 (Theorem 1.6).

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
