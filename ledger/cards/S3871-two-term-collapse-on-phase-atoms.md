---
id: S3871
aliases: [S3871]
kind: lemma
title: two-term collapse of a leader pair on each phase atom, with exact valuations
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3870]
related: [S3001, S2403, S2644]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md#thm-31]
referees: [attacks/round36-referee/referee-N31.md]
superseded_by:
tags: [project-b, phase-atom, two-term-collapse]
statement_sha: 76460523d5b418a7
---

## Statement

In the setting of [[S3870]], for a leader pair $\{l_1,l_2\}$, every $\zeta\in\mu_4$ and every $x\in Q_{12}(\zeta)$,
$$c_{l_1}\tau_{l_1}(x)+c_{l_2}\tau_{l_2}(x)=\hat c_{12}(\zeta)\,\tau_{l_1}(x),$$
and $e_{12}(\pm i\zeta_{12})=e_1-1$, $e_{12}(-\zeta_{12})=e_1-2$, $e_{\mathrm{diff}}\le e_1-3$.

## Description

Successor of the first sentence of S3001(1), with $\zeta_{12}$ fixed mod $\varpi^3$ ([[S3870]]). The route's valuation proof needs the mod $\varpi^3$ normalisation in its parentheses; the sealed card says mod $\varpi^2$ only.

Proof. $\tau_{l_2}(x)=\zeta\tau_{l_1}(x)$ on $Q_{12}(\zeta)$ gives the identity. Put $s:=u_1+\zeta_{12}u_2$, so $v_\varpi(s)\ge3$. Then $u_1+\zeta u_2=s+(\zeta\bar\zeta_{12}-1)\zeta_{12}u_2$, and $v_\varpi(\zeta\bar\zeta_{12}-1)$ equals $1$ for $\zeta=\pm i\zeta_{12}$ and $2$ for $\zeta=-\zeta_{12}$.

## Evidence

`attacks/round31-argon/36-leader-pair-absorption-k3-k5.md`, Theorem 3.1(1), proof line 136. R11, note on S3001, first bullet.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S3001(1), first sentence.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N31.md`): Correct. $\tau_{l_2}=\zeta\tau_{l_1}$ on the atom. With $s=u_1+\zeta_{12}u_2$, $v(s)\ge3$, the valuations of $\pm i-1$ and $-2$ give all three claims. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
