---
id: S32866
aliases: [S32866]
kind: theorem
title: chi(D^n_2) - n/2 tends to infinity
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S1125]
related: [S0311, S32860, S32867, S1125]
proofs: [attacks/round56-milestone/corollaries-of-the-milestone.md]
referees: []
superseded_by:
tags: [Dicke, second-layer, lower-bound, NORM-BASED]
lean:
statement_sha: 799e187d0a23f549
---

## Statement

$\chi(D^n_2)-\frac n2\to\infty$ as $n\to\infty$.

## Description

Target (1) of round 52 (R2 in its weakest form). The best unconditional bound is $\lfloor n/2\rfloor+1$ ([[S32860]]), one above [[S0311]]. Implied by [[S32867]] and by [[S1125]]; follows from the $W$-stability conjecture [[S32865]] ([[S32868]]).

Settled 2026-11-24 by [[S1125]]: $\chi(D^n_2)-\frac n2\ge n^{1+\epsilon}-\frac n2\to\infty$.

## Evidence

`attacks/round52-first-rungs/00-brief.md` (R2); `attacks/round52-first-rungs/03-d2-slope.md`.

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-24 closed: follows from [[S1125]] (`attacks/round56-milestone/corollaries-of-the-milestone.md`, Corollary 2). Kind changed from conjecture to theorem, status proved, `uses` += S1125, tag `open` removed, NORM-BASED added (inherited from S1125). Not refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
