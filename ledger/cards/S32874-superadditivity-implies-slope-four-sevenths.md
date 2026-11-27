---
id: S32874
aliases: [S32874]
kind: theorem
title: superadditivity up to one for a, b >= 7 (S32873) gives liminf chi(D^n_2)/n >= 4/7, hence R2 (S32867)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0314, S0371]
assumes: [S32873]
concludes: [S32867]
related: [S0309, S32875]
proofs: [attacks/round52-first-rungs/03-d2-slope.md]
referees: [attacks/round52-first-rungs/07-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, reduction]
lean:
statement_sha: a0880fbcad818e55
---

## Statement

If [[S32873]] holds, then $\liminf_n\chi(D^n_2)/n\ge\frac47$; in particular [[S32867]] holds. More generally, if $\chi(D^{a+b}_2)\ge\chi(D^a_2)+\chi(D^b_2)-C$ for all $a,b\ge a_0$, then $\liminf_n\chi(D^n_2)/n\ge(\chi(D^m_2)-C)/m$ for every $m\ge a_0$.

## Description

Reduction card. With $h(n)=\chi(D^n_2)-C$, superadditivity gives $h(km)\ge k\,h(m)$ for $m\ge a_0$. For $n=km+\rho$, $0\le\rho<m$, monotonicity ([[S0314]]) gives $\chi(D^n_2)\ge k(\chi(D^m_2)-C)+C$; divide by $n$ and let $k\to\infty$. With $C=1$, $m=7$ and $\chi(D^7_2)\ge5$ ([[S0371]]): $\frac47$.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.7 (Theorem G).

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
