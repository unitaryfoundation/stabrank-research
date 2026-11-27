---
id: S33420
aliases: [S33420]
kind: theorem
title: D_2-stability (S33289) implies R2 (S32867) - chi(D^m_2) >= ceil(m/2) - 2 + 2^(-w-1) beta m
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S32863]
assumes: [S33289]
concludes: [S32867]
related: [S33288, S33290, S33291, S32869]
proofs: [attacks/round52-first-rungs/25-referee-15.md]
referees: []
superseded_by:
tags: [Dicke, second-layer, stability, reduction]
lean:
statement_sha: 989ab57a04357f87
---

## Statement

If [[S33289]] holds with constants $\epsilon,\beta,w,m_0$, then $\chi(D^m_2)\ge\lceil\frac m2\rceil-2+2^{-w-1}\beta m$ for every $m\ge\max(m_0,6)$. In particular $\liminf_m\chi(D^m_2)/m\ge\frac12+2^{-w-1}\beta$, so [[S32867]] holds.

## Description

Reduction card, written by the referee of line 15. The hypothesis of S33289 applies to every set $S$ with $|S|\le\chi(D^m_2)+\epsilon m$, in particular to an optimal decomposition ($|S|=\chi(D^m_2)$), which therefore contains at least $\beta m$ states of support dimension $\le w$. For those, the linear span of the support has dimension $\le w+1$, so [[S32863]] gives $2^{-w-1}\beta m\le\chi(D^m_2)-\lceil\frac m2\rceil+1+\chi(D^m_2)2^{2-m}$. Since $\chi(D^m_2)\le\binom m2\le2^{m-2}$ for $m\ge6$, the last term is at most $1$.

Consequence: $D_2$-stability is at least as strong as the round-52 target R2, whatever $\epsilon$ is. If $\liminf_m\chi(D^m_2)/m=\frac12$, S33289 is false for every $\beta>0$. This corrects the Description of S33289 (which said only that slope $\frac12$ forces $\beta=O(2^w\epsilon)$). The excess parameter $\epsilon$ plays no role here; it matters only in [[S33291]].

The same argument with [[S33287]] at layer $k-1$ shows that the stability hypothesis of [[S33288]] implies $\chi(D^{n-2}_{k-1})\ge\chi(D^{n-4}_{k-2})+2^{-w-2}L$ when $n-3\ge2^{w+2}$, so the gain in S33288 is at most $\frac12\big(\chi(D^{n-2}_{k-1})-\chi(D^{n-4}_{k-2})\big)$ (referee file, Section 1.8).

## Evidence

`attacks/round52-first-rungs/25-referee-15.md`, Section 1.8 (item on S33289).

## History

- 2026-11-21 created in round 52 by referee line 25 (fix card for line 15).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
