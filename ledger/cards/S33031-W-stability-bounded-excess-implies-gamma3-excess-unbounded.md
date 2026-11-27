---
id: S33031
aliases: [S33031]
kind: theorem
title: reduction - W-stability at bounded excess (S32865) implies gamma(3,b) - b/2 tends to infinity (S33032), hence chi(D^n_2) - n/2 tends to infinity (S32866)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0030, S0320, S0326, S0373, S32800, S32801, S32802]
assumes: [S32865]
concludes: [S33032, S32866]
related: [S32868, S33030]
proofs: [attacks/round52-first-rungs/10-reduction-and-pure-case.md]
referees: [attacks/round52-first-rungs/19-referee-10.md]
superseded_by:
tags: [W-state, lower-bound, reduction, stability]
lean:
statement_sha: e4b015dab8adb363
---

## Statement

If [[S32865]] holds, with constants $\beta_K,w_K,m_K$ at excess $K$, then for every $K$ and every $b\ge m_K$, $\gamma(3,b)-\frac b2\ge\min\bigl(K,\ \beta_Kb/(11.2+20\cdot2^{w_K})\bigr)$. Hence $\gamma(3,b)-\frac b2\to\infty$ ([[S33032]]) and $\chi(D^n_2)-\frac n2\to\infty$ ([[S32866]]).

## Description

The bounded-excess version of [[S33030]], same proof. If an optimal $T$ has $|T|>\frac b2+K$ the bound holds; otherwise its slice set at $e_1$ has at most $\frac b2+K$ elements and W-stability at excess $K$ gives $\beta_Kb$ low-dimensional terms, which [[S32800]] and [[S32802]] charge against the excess. For fixed $K$ the second term exceeds $K$ once $b$ is large. The Dicke consequence uses $\chi(D^n_2)\ge\gamma(3,n-3)$ ([[S0320]]). [[S32868]] (line 03) reaches [[S32866]] from the same hypothesis through the cuts of the layer; this card reaches the stronger row statement [[S33032]].

## Evidence

`attacks/round52-first-rungs/10-reduction-and-pure-case.md`, Section 1.3 (Theorem R-bdd).

## History

- 2026-11-21 created in round 52 (wave 2) by line 10.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/19-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
