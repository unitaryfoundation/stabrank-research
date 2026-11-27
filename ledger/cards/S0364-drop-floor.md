---
id: S0364
aliases: [S0364]
kind: lemma
title: drop floor: every optimal decomposition of psi_{a,b}, b >= 2, has a term annihilated by a projection with |u_R| >= 2
status: refereed
priority: archived
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0316, S0318, S0030, S0337]
related: [S0336]
proofs: [attacks/dicke-program/proofs/separability_3b/REPORT.md, attacks/round36-referee/referee-N106.md]
referees: [attacks/round36-referee/referee-N111.md]
superseded_by:
tags: [W-state, structure, separability]
statement_sha: e21867b70a44e042
---

## Statement

Let $a\ge1$, $b\ge2$, and let $T$ be an optimal decomposition of $\psi_{a,b}$. Then some term $s\in T$ has an element $(u,v)$ of its Lagrangian with $|u_R|\ge2$, and some triple $(u,v,\epsilon)$ with $|u_R|\ge2$ has drop at least $1$ on $T$.

## Description

Proposition 2 of the report. If no term had an $X$-direction on $R$, every term would be $t\otimes|y\rangle$ and $T$ would have at least $b\lceil a/2\rceil>\lceil a/2\rceil\lceil b/2\rceil$ terms; the parity of $|u_R|$ is from [[S0316]]. With the side exchange: for $a,b\ge2$ every optimal decomposition is $c$-separable with $c=1/\min(a,b)$. Hence at $a=3$ the $\frac13$-separability of [[S0336]] holds for every $b\ge3$ for a trivial reason, and the data at (3,3) and (3,4) are not evidence for [[S0336]].

## Evidence

`attacks/dicke-program/proofs/separability_3b/REPORT.md` (Section 2, Corollary 3); the minimum drops over the complete lists are $1$ on each side (`structure_complete_cells.json`).

## History

- 2026-10-03 card created from `attacks/dicke-program/proofs/separability_3b/REPORT.md`; unrefereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N111.md`): Correct. N106's proof closes: S0316 parity; all $u_R=0$ forces $|T|\ge b\lceil a/2\rceil>\lceil a/2\rceil\lceil b/2\rceil\ge\gamma(a,b)$ (S0030, S0318); the opposite sign annihilates the term, so the drop is at least $1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
