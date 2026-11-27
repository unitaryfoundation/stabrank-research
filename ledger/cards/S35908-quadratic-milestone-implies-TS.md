---
id: S35908
aliases: [S35908]
kind: theorem
title: reduction - the quadratic milestone gamma(m,m) >= c0 m^2 (S0338) implies wall removal TS (S35906) for every kappa, with m' = m and C = max(1, 1/c0)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0004, S0030]
assumes: [S0338]
concludes: [S35906]
related: [S35907, S35903, S0339]
proofs: [attacks/round54-second-layer/04-operator-uncertainty.md]
referees: [attacks/round54-second-layer/05-referee-04.md]
superseded_by:
tags: [reduction, W-state, second-layer, operator-picture, round54]
lean:
statement_sha: f287d91bdc05b7db
---

## Statement

If there are $c_0>0$ and $m_0$ with $\gamma(m,m)\ge c_0m^2$ for all $m\ge m_0$ (the form of [[S0338]]), then for every $\kappa\in(0,1)$ the statement of [[S35906]] holds with $m'=m$, $C=\max(1,1/c_0)$ and the same $m_0$.

## Description

Take $T'$ to be the product decomposition $(\sum_i\sigma_i)\otimes(\sum_j\sigma_j)$ of $W_m\otimes W_m$, with $\sigma_i\propto|e_{2i-1}\rangle+|e_{2i}\rangle$ and $|e_m\rangle$ for odd $m$, the optimal decomposition of [[S0030]] on each side. Then $|T'|=\lceil m/2\rceil^2\le m^2\le|T|/c_0$, and every term has $B$-support dimension at most $1\le\lfloor m^{1-\kappa}\rfloor$, so wall-freeness holds vacuously. Together with [[S35907]], this places S35906 between S0338 and superlinearity; that is the restatement check of the proof file.

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 2, Proposition 8.

## History

- 2026-11-22 created in round 54 by line 04.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
