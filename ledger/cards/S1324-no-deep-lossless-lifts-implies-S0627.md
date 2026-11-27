---
id: S1324
aliases: [S1324]
kind: theorem
title: S1322 (no deep lossless 0/1 lifts) implies S0627, hence the goal
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0585]
assumes: [S1322]
concludes: [S0627]
related: [S1000, S1323, S0628, S0023, S0373]
proofs: [attacks/round29-depth/36-unit-tower-growth.md]
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [reduction, 0/1-target, round29]
lean:
statement_sha: 6c4830e50ba4db68
---

## Statement

If [[S1322]] holds with constant $C$, then $A_{01}(M)\le C\log_2M$ for all $M\ge2$ and $A_{01}(1)=0$ ([[S0585]]); in particular for every $\theta\in(0,\frac12)$ there is $C'$ with $A_{01}(M)\le C'M^\theta$ for all $M\ge1$ ([[S0627]]).

## Description

Take $k=0$ in [[S1322]]: $\varphi$ is the empty stabilizer state (the scalar $1$), $\Phi$ is the identity, and every $0/1$ vector $t$ with $\chi(t)=M\ge2$ is its own lossless lift, so $e^{\min}(t)\le C\log_2M$; take the supremum. (To avoid the $0$-qubit convention take $k=1$, $\varphi=\delta_0$, $\tilde t=|0\rangle t$: $\chi(|0\rangle t)=\chi(t)$ by [[S0373]](4) and $\Phi\tilde t=t$.) $M=1$ and the last step are as in [[S1000]]. With [[S0628]] this gives the goal [[S0023]]. Written so that the build's Weights give [[S1322]] its chain to the goal; [[S1322]] is implied by [[S0925]] ([[S1323]]), so it is a weaker target.

## Evidence

- `attacks/round29-depth/36-unit-tower-growth.md` Section 6 and Hand-back item 4.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed Correct by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 3): $k=0$ (or $k=1$, $\varphi=\delta_0$) gives $A_{01}(M)\le C\log_2M$, $A_{01}(1)=0$ as in [[S1000]], and $C\log_2M\le C_\theta M^\theta$ for every $\theta\in(0,\frac12)$, which is [[S0627]] with any exponent; `assumes`/`concludes` checked. The $k=1$ remark was added to the Description. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
