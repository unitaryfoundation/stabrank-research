---
id: S1000
aliases: [S1000]
kind: theorem
title: S0925 (0/1 log depth law over all rank-attaining spans) implies S0627, hence the goal
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0585]
assumes: [S0925]
concludes: [S0627]
related: [S0628, S0023, S0921, S0922]
proofs: [attacks/round29-depth/20-referee-16.md]
referees: [attacks/round29-depth/25-referee-wave.md]
superseded_by:
tags: [reduction, 0/1-target, exchange, round29]
statement_sha: 3052a89d7e4bb2dd
---

## Statement

If there is a constant $C$ such that $e^{\min}(V,t)\le C\log_2M$ for every stabilizer-spanned $V$ of dimension $M\ge2$ and every $t\in V\cap\{0,1\}^{2^n}$ with $\chi(t)=M$ ([[S0925]]), then $A_{01}(M)\le C\log_2M$ for all $M\ge2$ and $A_{01}(1)=0$ ([[S0585]]); in particular, for every $\theta\in(0,\frac12)$ there is $C'$ with $A_{01}(M)\le C'M^\theta$ for all $M\ge1$ ([[S0627]]).

## Description

Two lines. For $M\ge2$, $e^{\min}(t)$ is the minimum of $e^{\min}(V,t)$ over the rank-attaining spans $V$ of $t$ ([[S0100]]), each $\le C\log_2M$ by hypothesis; take the supremum over $t$. For $M=1$, $t=cs$ with $s$ a stabilizer state and $c\in\mu_4$ (the entries of $s$ are units, those of $t$ equal $1$), so $t\in L_S(\mathrm{span}\,s)$ and $e^{\min}(t)=0$. Finally $C\log_2M\le C'M^\theta$. Combined with [[S0628]] (refereed) this gives $\chi(T^{\otimes m})\ge m^\alpha$ for every $\alpha$ and the goal [[S0023]]. Written so that the build's Weights give [[S0925]] its chain to the goal.

## Evidence

- `attacks/round29-depth/20-referee-16.md` Section 7.

## History

- 2026-10-10 created in round 29 by route 20 (referee of route 16), id from route 20's block S1000 to S1019.
- 2026-10-10 refereed Correct by round 29 route 25 (`attacks/round29-depth/25-referee-wave.md` Section 4): both lines re-derived (a rank-attaining span always exists, S0925 quantifies over all $n$; $M=1$ gives $c\in\mu_4$; $\log_2M\le C_\theta M^\theta$). Frontmatter checked: `assumes`/`concludes` set, hypothesis not repeated in `uses`, `uses` are definitions, the onward step to the goal is [[S0628]] (refereed). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
