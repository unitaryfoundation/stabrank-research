---
id: S35265
aliases: [S35265]
kind: theorem
title: reduction - chi(W_m (x) W_m (x) W_m) >= c m^(2+eps) implies chi(D^n_3) >= c' n^(2+eps), hence S0622 at k = 3 and the goal S0023
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S34130, S0314, S0623]
assumes: [S35263]
concludes: [S0622]
related: [S0023, S35211, S35264, S35212]
proofs: [attacks/round53-pg/02-support-rank-adversary.md]
referees: [attacks/round53-pg/08-referee-02.md]
superseded_by:
tags: [W-state, Dicke, third-layer, reduction, goal-chain]
lean:
statement_sha: f1028c4210dae235
---

## Statement

If $\chi(W_m^{\otimes3})\ge c\,m^{2+\varepsilon}$ for all $m$, then $\chi(D^n_3)\ge c\,3^{-2-\varepsilon}(n-2)^{2+\varepsilon}$ for all $n\ge3$; in particular [[S0622]] holds at $k=3$.

## Description

Proof. [[S34130]] gives $\chi(D^{3m}_3)\ge\chi(W_m^{\otimes3})$. For general $n$ write $n=3m+r$ with $0\le r\le2$; slice monotonicity ([[S0314]]: $\langle0|_n$ maps $D^n_3$ to $D^{n-1}_3$) gives $\chi(D^n_3)\ge\chi(D^{3m}_3)\ge c\,m^{2+\varepsilon}$ and $m\ge(n-2)/3$. Then [[S0623]] gives the goal [[S0023]].

With [[S35264]] this places [[S35263]] inside the chain S35211 $\Rightarrow$ S35263 $\Rightarrow$ S0622 $\Rightarrow$ S0023, parallel to [[S35212]].

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Proposition 1.10(c).

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
