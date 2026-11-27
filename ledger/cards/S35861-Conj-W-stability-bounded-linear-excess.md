---
id: S35861
aliases: [S35861]
kind: conjecture
title: W-stability at every bounded linear excess - decompositions of W_m with at most C m terms contain beta m terms of support dimension at most w meeting weight 1
status: stated
priority: parked
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S32865, S32869, S35860, S35862, S35863, S1125]
proofs: []
referees: []
superseded_by:
tags: [W-state, W-stability, second-layer, open, layer-1]
lean:
statement_sha: e4240c2e30348379
---

## Statement

For every $C\ge1$ there are $\beta>0$ and an integer $w\ge0$ such that for all large $m$: every decomposition $W_m=\sum_{t\in T}c_tt$ into $|T|\le Cm$ pairwise non-proportional stabilizer states with nonzero coefficients has at least $\beta m$ terms $t$ with $\dim\mathrm{supp}\,t\le w$ and $\mathrm{supp}\,t\cap\{x:|x|=1\}\ne\emptyset$.

## Description

The large-excess form of W-stability: [[S32865]] is bounded excess, [[S32869]] is at most $(\frac12+\epsilon)m$ terms; this card strengthens both to any linear number of terms. It is a statement about layer 1 only. It gives $\chi(D^n_2)/n\to\infty$ by the face argument (S35862(a)): restricting a decomposition of $\delta_{n,2}$ to the $n$ faces $x_i=1$ gives decompositions of $W_{n-1}$, and a term of dimension $\le w+1$ contains at most $(w+2)^2/2$ weight-2 points, so it serves at most $(w+2)^2$ faces.

Limits: false if $C$ may grow like $2\lceil\log_2m\rceil+3$ ([[S35860]], S35862(c)), so the face route through this card proves at most $cn\log n$, never [[S1125]]. It implies S35863 (S35862(d)). Not known to follow from [[S1125]] or [[S0338]]; the staircase lift (round 53 S35655) shows $w(C)\ge2C-1$ is needed.

## Evidence

`attacks/round54-second-layer/03-adversary.md`, Sections 1.3 and 2.

## History

- 2026-11-22 created in round 54 by line 03.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
