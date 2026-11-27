---
id: S0070
aliases: [S0070]
kind: proposition
title: flag recursion with mass-based section bounds is capped at alpha >= 2 (route 57)
status: refereed
priority: archived
date: 2026-09-28
round: attacks/round23-capture
uses: [S0041]
proofs: [attacks/round23-capture/57-target42.md]
tags: [barrier, exact]
referees: [attacks/round37-referee/referee-R22.md]
statement_sha: beb123e168839d62
---

## Statement

(Cor 2.2) Any flag recursion for the Schur-cube exponent that uses a mass-based hyperplane-section bound is capped at $\alpha\ge2$: the rational-normal-curve cone is $2^s$-divisible, every proper hyperplane section is heavy, yet $h_Q(k)\le(c+1)D_k(L)$. (Prop 3.1) Local richness is insufficient (random sets reach $\alpha=3$). (Prop 3.2) Delsarte / weight counting is capped (concatenated GV+RM codes).

## Description

Barriers for Target 4.2 ([[S0071]]); the best exponent there stayed $\alpha(\gamma)=\min\{3,1+2/(3\gamma)\}$, i.e. $\alpha\ge2$ in the tiling regime. Superseded in importance by the closure lemma [[S0047]], which proves the tiling theorem directly with $\alpha=1$.

## Evidence

`attacks/round23-capture/REPORT.md` (Route 57 hand-back).

## History

- 2026-10-02 card created (backfill of round 23).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R22.md`): Correct. Cone divisibility, sections $\ge\lvert Q\rvert/4$, cover bound, flag cap, random $L$-rich sets and the GV+RM competitor all rederived with constants. Routes 49, 55 are pruned; the recursion rederives in one line. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
