---
id: S33124
aliases: [S33124]
kind: theorem
title: W-stability at linear excess (S32869) implies W-mass stability (S33122) with eta = beta 2^(-w)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: [S32869]
concludes: [S33122]
related: [S33127]
proofs: [attacks/round52-first-rungs/13-magic-qubit-W.md]
referees: [attacks/round52-first-rungs/20-referee-13.md]
superseded_by:
tags: [W-state, stability, reduction]
lean:
statement_sha: 96d620057e7f1357
---

## Statement

If [[S32869]] holds with constants $\epsilon,\beta,w,m_0$, then [[S33122]] holds with $\epsilon$, $\eta=\beta2^{-w}$ and $m_0$.

## Description

Reduction card. The $\beta m$ states of support dimension at most $w$ given by [[S32869]] contribute at least $\beta m2^{-w}$ to $\sum_{t\in S}2^{-\dim\operatorname{supp}t}$, and the other terms contribute nonnegatively.

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Section 1.6 (the line after the two definitions).

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/20-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
