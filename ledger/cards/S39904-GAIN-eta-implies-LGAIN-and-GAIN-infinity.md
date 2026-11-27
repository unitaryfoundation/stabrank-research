---
id: S39904
aliases: [S39904]
kind: proposition
title: reduction - GAIN_eta implies LGAIN_(eta,c) for every c in (0,1) and implies GAIN_infinity
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39900, S4483]
assumes: [S39901]
concludes: [S39902, S39903]
related: [S39905]
proofs: [attacks/round61-gain/01-formulation-small-cases.md]
referees: [attacks/round61-gain/05-referee-01.md]
superseded_by:
tags: [full-support, W-state, gain, reduction, round61]
lean:
statement_sha: 427c1d47adad7244
---

## Statement

If GAIN$_\eta$ (S39901) holds with some $\eta>0$, then LGAIN$_{\eta,c}$ (S39903) holds for every $c\in(0,1)$, and GAIN$_\infty$ (S39902) holds.

## Description

Proof. For $m>1/(1-c)$ we have $\lceil cm\rceil\le m-1$, so $Q(\lceil cm\rceil)\le Q(m-1)$ because $Q$ is nondecreasing (S4483), and $\mathrm{fs}(W_m)\ge m^\eta Q(m-1)\ge m^\eta Q(\lceil cm\rceil)$. And $G(m)\ge m^\eta\to\infty$. $\square$

LGAIN and GAIN$_\infty$ are incomparable as stated. LGAIN allows bounded $G$ when $Q(m-1)\ge m^\eta Q(cm)$, and GAIN$_\infty$ allows $G$ growing like $\log\log m$.

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §1.2(a).

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
