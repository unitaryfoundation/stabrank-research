---
id: S33125
aliases: [S33125]
kind: theorem
title: W-stability at bounded excess (S32865) implies W-mass stability at bounded excess (S33123)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: [S32865]
concludes: [S33123]
related: [S33128]
proofs: [attacks/round52-first-rungs/13-magic-qubit-W.md]
referees: [attacks/round52-first-rungs/20-referee-13.md]
superseded_by:
tags: [W-state, stability, reduction]
lean:
statement_sha: 17d371e2a39765df
---

## Statement

If [[S32865]] holds, then [[S33123]] holds.

## Description

Reduction card. For fixed $K$, [[S32865]] gives $\beta_K,w_K,m_K$ such that every spanning family with at most $\frac m2+K$ elements, $m\ge m_K$, has at least $\beta_Km$ elements of support dimension at most $w_K$, so its mass $\sum2^{-\dim}$ is at least $\beta_K2^{-w_K}m\to\infty$.

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Section 1.6.

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/20-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
