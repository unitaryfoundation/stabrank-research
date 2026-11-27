---
id: S32870
aliases: [S32870]
kind: theorem
title: W-stability at linear excess (S32869) implies R2, liminf chi(D^n_2)/n >= 1/2 + min(eps, beta 2^(-w-2)) (S32867)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S32863]
assumes: [S32869]
concludes: [S32867]
related: [S32868]
proofs: [attacks/round52-first-rungs/03-d2-slope.md]
referees: [attacks/round52-first-rungs/07-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, W-state, reduction]
lean:
statement_sha: 49cc1102cf932656
---

## Statement

If [[S32869]] holds with constants $\epsilon,\beta,w$, then $\liminf_n\chi(D^n_2)/n\ge\frac12+\min(\epsilon,\beta2^{-w-2})$; in particular [[S32867]] holds.

## Description

Reduction card. The quantitative inequality of [[S32868]] with $\kappa=\epsilon(n-1)$: $\chi(D^n_2)\ge\min\{(\frac12+\epsilon)(n-1),\ \frac n2-2+\beta2^{-w-2}(n-1)\}$. The proof is the same: a slice $x_1=1$ of an optimal decomposition of $\delta_{n,2}$ is a decomposition of $W_{n-1}$ with at most $r$ terms, and [[S32863]] bounds the number of its low-dimensional preimages by $2^{w+2}(r-\lceil\frac n2\rceil+2)$.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.5 (Theorem H, part 2).

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
