---
id: S33192
aliases: [S33192]
kind: theorem
title: corrected reduction - Hamming configurations with independent X-parts (S33191) give liminf chi(D^n_2)/n >= 4/7, hence R2 (S32867)
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S33190]
assumes: [S33191]
concludes: [S32867]
related: [S33097, S32866, S32874, S33193]
proofs: [attacks/round52-first-rungs/12-superadditivity.md, attacks/round52-first-rungs/21-referee-12.md]
referees: []
superseded_by:
tags: [Dicke, second-layer, reduction]
lean:
statement_sha: 5ae01a1ce0842428
---

## Statement

If [[S33191]] holds, then $\liminf_n\chi(D^n_2)/n\ge\frac47$; in particular [[S32867]] holds. More generally, if for some $m,k$ and $n_0$ every $n\ge n_0$ has an optimal decomposition of $\delta_{n,2}$ containing data as in the hypothesis of [[S33190]] (with $|P|=m$ and $k$ terms), then $\liminf_n\chi(D^n_2)/n\ge k/m$.

## Description

Reduction card; corrects [[S33097]], whose proof applies [[S33095]] to configurations whose $X$-parts may be dependent, where that lemma fails. [[S33190]] gives $\chi(D^n_2)\ge\chi(D^{n-m}_2)+k$ for $n\ge n_0$; iterating $\lfloor(n-n_0)/m\rfloor+1$ times lands in $[n_0-m,n_0)$, so $\chi(D^n_2)\ge k\lfloor(n-n_0)/m\rfloor$; divide by $n$. With $(7,4)$: $\frac47>\frac12$. With $(6,3)$ only $\chi(D^n_2)-\frac n2\ge\chi(D^{n-6}_2)-\frac{n-6}2$.

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.7 (Theorem 6); `attacks/round52-first-rungs/21-referee-12.md`, Section 6.2.

## History

- 2026-11-21 created in round 52 (wave 2) by referee line 21 as the corrected form of [[S33097]] (proposed: `superseded_by: S33192` on S33097).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
