---
id: S0767
aliases: [S0767]
kind: theorem
title: e_min(1_{Lambda_2}) >= 2 on F_2^7 whatever chi(D^7_2) is, and = 2 if chi(D^7_2) = 6
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0041, S0100, S0101, S0371, S0726, S0766, S4200]
related: [S0347, S0726, S0727, S0721]
proofs: [attacks/round29-depth/08-layer-followups.md]
referees: [attacks/round29-depth/21-referee-08.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange]
lean:
statement_sha: 3ebd3ef7eb179d5b
---

## Statement

On $\mathbb F_2^7$, every decomposition of $\mathbf 1_{\Lambda_2}$ into at most $6$ stabilizer states has depth $\ge2$; hence $e^{\min}(\mathbf 1_{\Lambda_2})\ge2$, and if $\chi(D^7_2)=6$ then $e^{\min}(\mathbf 1_{\Lambda_2})=2$.

## Description

[[S0346]](1): depth $\le1$ forces at least $\rho_2(\delta_{7,2})$ terms, which is $7$ by [[S0766]]. As $\chi(D^7_2)\le6$ ([[S0371]]), every rank-attaining span $V$ has dimension $\le6$, and by [[S0101]] some stabilizer basis of $V$ presents $t$ with depth $e^{\min}(V,t)$, so $e^{\min}(V,t)\ge2$. If $\chi=6$, the six-term witness (Lean `DickeD72Rank6`) spans a rank-attaining $V$ with $e^{\min}(V,t)=2$ (route 06, Computed 4.1), giving equality. S0346 had the depth bound only for at most five terms. Route 06's open case at $(7,2)$ is thereby reduced to the upper bound when $\chi=5$.

## Evidence

Route file section B, Corollary B.9.

## History

- 2026-10-10 created in round 29 by route 08.
- 2026-10-10 refereed by round 29 route 21 (`attacks/round29-depth/21-referee-08.md` (f)): Correct after fix. `uses` gains [[S0726]] (route 06 Computed 4.1, the six-term witness span with $e^{\min}(V,t)=2$, needed for the equality when $\chi=6$). The lower bound needs only S0346(1), S0766 and $\chi\le6$ (S0371); S0101 is not needed there. Status set to refereed.
- 2026-10-30 Round 36: uses S0346(1), valid for every decomposition with no optimality needed, so six non-optimal terms are covered; it stands in S4200. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
