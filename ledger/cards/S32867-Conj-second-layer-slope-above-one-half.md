---
id: S32867
aliases: [S32867]
kind: theorem
title: R2 - liminf chi(D^n_2)/n > 1/2
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S1125]
related: [S0311, S0350, S0368, S1125, S32866]
proofs: [attacks/round56-milestone/corollaries-of-the-milestone.md]
referees: []
superseded_by:
tags: [Dicke, second-layer, lower-bound, NORM-BASED]
lean:
statement_sha: 3609195bda238442
---

## Statement

$\liminf_{n\to\infty}\chi(D^n_2)/n>\frac12$.

## Description

Target R2 of round 52: a slope above the linear bound [[S0311]]. Implies [[S32866]]; implied by [[S1125]] and by $\lambda(a)>\frac12$ for one fixed $a$ ([[S0350]], via [[S0320]]). Reductions into it: [[S32870]] (linear-excess $W$-stability), [[S32872]] (good-triple form of [[S0368]]), [[S32874]] (superadditivity up to one).

Settled 2026-11-24 by [[S1125]]: $\chi(D^n_2)/n\ge n^\epsilon\ge1$ for all large $n$, so the liminf is infinite.

## Evidence

`attacks/round52-first-rungs/00-brief.md`; `attacks/round52-first-rungs/03-d2-slope.md`.

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-24 closed: follows from [[S1125]] (`attacks/round56-milestone/corollaries-of-the-milestone.md`, Corollary 3). Kind changed from conjecture to theorem, status proved, `uses` += S1125, tag `open` removed, NORM-BASED added (inherited from S1125). Not refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
