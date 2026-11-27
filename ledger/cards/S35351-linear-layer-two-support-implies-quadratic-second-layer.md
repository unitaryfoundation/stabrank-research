---
id: S35351
aliases: [S35351]
kind: theorem
title: reduction - linear support rank at layer 2 (S_2(K) <= C K) implies chi(D^n_2) >= binom(n,2)/C, the milestone S0338
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S35345]
assumes: [S35348]
concludes: [S0338]
related: [S35347, S35350, S0320]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, second-layer, reduction, ladder]
lean:
statement_sha: b807fbc0e2e036f2
---

## Statement

If there is $c>0$ such that every nonzero $g$ supported on the weight-$2$ layer satisfies $\chi(g)\ge c\,|\mathrm{supp}\,g|$ ([[S35348]]), then $\chi(D^n_2)\ge c\binom n2$ for all $n\ge2$, so $\chi(D^n_2)=\Omega(n^2)$ ([[S0338]]).

## Description

Apply the hypothesis to $g=\delta_{n,2}$ ([[S35345]](3)). The hypothesis is strictly about more vectors than S0338 (all weight-2 vectors, all coefficients); no converse is known.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.4 (R3).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
