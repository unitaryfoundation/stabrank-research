---
id: S3771
aliases: [S3771]
kind: lemma
title: at most one of the four anchor atoms of a deep 3-cell vanishes, with its location
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3760, S3761, S3762]
related: [S2981, S3770]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N19.md]
superseded_by:
tags: [project-b, deep-cells, parity-sub-hull]
statement_sha: d15f3f683f639453
---

## Statement

In the setting of [[S3762]], let $m=3$, $c_{l_j}\in\mathbb Q(i)$, $e_1=e_2>e_3\ge1$, and put $\Theta(q_{12},q_{13}):=\eta_0-2q_{12}c_{l_2}\zeta_{12}^*-2q_{13}c_{l_3}\zeta_{13}^*$ for $(q_{12},q_{13})\in\{0,1\}^2$. Then at most one of the four values is $0$. If $e_3=2$, only $\Theta(0,1)$ can be $0$. If $e_3\ne2$ and $e_1\ne2$, none is $0$. If $e_1=2$, then $e_3=1$ and only one of $\Theta(1,0),\Theta(1,1)$ can be $0$.

## Description

Route 35 Theorem 2.1(4)(b), first sentence. $\Theta(0,0)=\eta_0\ne0$. For $e_3=2$ one has $e_1\ge3$, and $\Theta(1,*)$ has unique least valuation $2-e_1<0$. For $e_1=2$, $e_3=1$: $\Theta(0,1)$ has unique least valuation $0$, and $\Theta(1,0)-\Theta(1,1)=2c_{l_3}\zeta_{13}^*\ne0$. The middle case is [[S3770]].

The sealed S2981 summary argues via "the difference between any two distinct sign pairs"; that sentence does not by itself exclude two zeros. The valuation cases above do. Without valuations two zeros are possible, namely $\Theta(1,0)=\Theta(0,1)=0$ when $c_{l_2}\zeta_{12}^*=c_{l_3}\zeta_{13}^*=\frac12\eta_0$: see S3773.

## Evidence

- `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(4)(b), line 153.
- `scripts/r31_35_codim2_hull_kraft_check.py`, Test 3B, $2880$ exceptional configurations (route section 7). Not re-run in round 35.

## History

- 2026-10-30 created in round 35 by agent recard-35, successor of the "at most one atom" clause of S2981(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N19.md`): Correct. The three cases exhaust the range and each was checked term by term. At $e_1=2$, $e_3=1$ is forced, $\Theta(0,1)$ has least valuation $0$ uniquely, and $\Theta(1,0)-\Theta(1,1)=2c_{l_3}\zeta_{13}^*\ne0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
