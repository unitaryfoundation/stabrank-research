---
id: S33291
aliases: [S33291]
kind: theorem
title: D_2-stability (S33289) implies the layer-3 slope gap (S33290)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S33288]
assumes: [S33289]
concludes: [S33290]
related: [S33287, S32868, S32870]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, stability, reduction]
lean:
statement_sha: 0def1d60181c870d
---

## Statement

If [[S33289]] holds with constants $\epsilon,\beta,w,m_0$, then $\chi(D^n_3)-\chi(D^{n-2}_2)\ge\min(\epsilon,\beta2^{-w-4})(n-2)$ for all $n$ with $n-2\ge m_0$ and $n-1\ge2^{w+4}$; in particular [[S33290]] holds.

## Description

Reduction card. [[S33288]] at $k=3$ with $\kappa=\epsilon(n-2)$, $L=\beta(n-2)$, and $2^{-w-3}-\frac1{n-1}\ge2^{-w-4}$. The layer-2 analog is [[S32870]] ($W$-stability gives slope above $\frac12$). By the cap in S33288, no stability statement of this kind gives more than a constant factor between the layers.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.6.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
