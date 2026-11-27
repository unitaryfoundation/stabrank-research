---
id: S36030
aliases: [S36030]
kind: question
title: Q-DR with capped restriction values - do even stabilizer configurations satisfying the layer-2 system and the dichotomy-restriction inequality with values min(chi, floor(n/2)+1) have at least (1/2 + eps) n members
status: stated
priority: parked
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S35611, S35660, S35780, S35781]
assumes: []
concludes: []
related: [S35783, S35782, S32860, S32867, S1125]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, open, combinatorics]
lean:
statement_sha: 329b75c06d2bf78d
---

## Statement

For a flat $L\subseteq\mathbb F_2^n$ put $\beta^*(L)=\min\big(\chi(\delta_{n,2}\mathbf 1_L),\lfloor n/2\rfloor+1\big)$, and let $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$, $E^{(2)}=\{x:|x|\equiv2\ (4),\ |x|\ge6\}$. A *configuration* is a finite set $\Sigma$ of pairwise non-proportional stabilizer states supported in the even-weight strings; write $A_t$ for the support flat of $t\in\Sigma$, $J_t=|A_t\cap E^{(2)}|$, and call $t$ full on a flat $W$ if $W\subseteq A_t$, partial if $\emptyset\ne A_t\cap W\ne W$. Is there $\epsilon>0$ such that for all large $n$ every configuration $\Sigma$ satisfying all of the following has $|\Sigma|\ge(\frac12+\epsilon)n$?
(1) $\#\{t:A_t\cap L\ne\emptyset\}\ge\beta^*(L)$ for every flat $L$.
(2) The inequalities (I2), (I3), (I4) (both forms), (I6) of `attacks/round54-second-layer/01-inequality-system.md` Section 1.1, with $K=|\Sigma|$, the junk counts $J_t$, and cancelling groups read as unions of components of the graph joining $s,t$ when $A_s\cap A_t\cap E^{(2)}\ne\emptyset$.
(3) For every cut $[n]=A\sqcup B$: $\sum_t\mathrm{SR}_{A|B}(t)\ge\beta^*(\{x_B=0\})+\beta^*(\{x_A=0\})-1$.
(4) For every flat $W$ with at most one full member, and for every flat $W$ that equals $A_t$ for each member $t$ full on it: $|(W\cap\Lambda_2)\cup\bigcup_{t\text{ partial}}(A_t\cap W)|\ge2^{\dim W}/\mathcal B(\#\mathrm{full})$ whenever $\#\mathrm{full}\ge1$; and the inequality (ii) of [[S35660]] with $Z=W\cap\Lambda_2$.
(5) (DR, [[S35781]] for $g=\delta_{n,2}$) For every flat $W$ with $F\ge1$ full members: $|(W\cap\Lambda_2)\cup\bigcup_{t\text{ partial}}(A_t\cap W)|\ge2^{\dim W}/\mathcal B(F)$ or $\#\{t\text{ partial on }W\}\ge\beta^*(W)$.

## Description

The corrected form of [[S35783]]. That card's values "$\lfloor n/2\rfloor+1$" at every flat do not hold for real decompositions: in the basis decomposition only one term meets $L=\{y\}$, $|y|=2$. So a yes there does not give R2. Using the true values $\chi(\delta_{n,2}\mathbf 1_L)$ instead makes the question equivalent to R2 through (1) at $L=\mathbb F_2^n$. The cap at $\lfloor n/2\rfloor+1$ avoids both problems.
- A yes gives R2 ([[S32867]]). An optimal decomposition, projected to Even, is linearly independent and satisfies (1)-(5) with the true values, hence with $\beta^*\le\chi$.
- R2 does not give a yes: configurations need not be decompositions, and $\beta^*\le\lfloor n/2\rfloor+1$ everywhere.
- The answer is at least $\lfloor n/2\rfloor+1$ ([[S32860]], at $L=\mathbb F_2^n$). The caps of [[S35782]] ($\frac{3n}2+O(\log n)$, all of (1)-(5)) and [[S35780]] (fails only (5), at $\mathrm{Even}\cap\{x_1=0\}$) are unchanged under $\beta^*$.
- Any $\beta$ between the proved lower bounds and $\beta^*$ gives the same three facts.
- Conditions (2) and (4) are the support-level forms of the face lemma [[S35611]] and the flat dichotomy [[S35660]] transferred to layer 2.

## Evidence

`attacks/round54-second-layer/08-referee-01.md`, Sections 1 (S35783 verdict) and 2.9; the system itself is Section 1.1 of `attacks/round54-second-layer/01-inequality-system.md`.

## History

- 2026-11-22 created in round 54 by referee 08 (of line 01), correcting S35783.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
