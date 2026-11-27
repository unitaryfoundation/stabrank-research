---
id: S34344
aliases: [S34344]
kind: theorem
title: single-hull cleaning above 2 mu implies weak HW_2 - rho(mu) - 2 mu -> infinity gives h_2(n) - n -> infinity and h_3(n) - n -> infinity; rho >= (2 + delta) mu gives h_2(n) >= (1 + delta/8)(n - 1)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S33892, S34342, S34343]
assumes: [S34345]
concludes: [S34520]
related: [S33565, S33895]
proofs: [attacks/round52-first-rungs/55-hw2-matchings.md]
referees: [attacks/round52-first-rungs/61-referee-55.md]
superseded_by:
tags: [Dicke, restricted-class, reduction, junk]
lean:
statement_sha: 0772ed10df7bd34f
---

## Statement

With $\rho$ as in [[S34342]] and $h_k$ as in [[S33892]]: (a) if $\rho(\mu)-2\mu\to\infty$ ([[S34345]]), then $h_2(n)-n\to\infty$ (the weak form of [[S33894]]) and $h_3(n)-n\to\infty$; (b) if $\rho(\mu)\ge(2+\delta)\mu$ for all large $\mu$, with $0<\delta\le1$, then $h_2(n)\ge(1+\frac\delta8)(n-1)$ and $h_3(n)\ge(1+\frac\delta8)(n-2)$ for all large $n$.

## Description

Only the weak form of [[S33894]] is concluded. (a) If $|T|\le n+c$, the dichotomy of [[S34342]] gives a term with at least $\lceil n/2\rceil-c-1$ singly covered pairs (since $n(n-1)/(n+c)\ge n-1-c$), so $|T|\ge1+\rho(\lceil n/2\rceil-c-1)\ge n+c+3$ once $\rho(\mu)\ge2\mu+3c+4$. (b) The dichotomy with $\epsilon=\frac12-\frac\delta8$. Layer 3 by slicing, $h_3(n)\ge h_2(n-1)$ ([[S33892]](1)); the weak layer-3 conclusion is the uncarded weak form of [[S33565]] (compare [[S33895]]). The constant $2$ is the threshold of this route: decompositions with most pairs covered twice already need about $2n$ terms by covering, and the window lemma needs singly covered pairs. Even superlinear $\rho$ yields only $h_2(n)\ge(2-o(1))n$ here, so the strong form of [[S33894]] is not reached.

## Evidence

`attacks/round52-first-rungs/55-hw2-matchings.md`, Section 1.5 (Theorem 1.5).

## History

- 2026-11-22 created in round 52 by line 55.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/61-referee-55.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
