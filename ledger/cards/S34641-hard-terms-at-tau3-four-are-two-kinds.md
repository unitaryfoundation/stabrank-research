---
id: S34641
aliases: [S34641]
kind: lemma
title: if tau_3(4) = 7, every term of a minimal family is either Schmidt rank 4 on a plane H_d or Schmidt rank 2 on a line inside E (reduced form)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33920, S34430, S34431, S34435, S34640]
related: [S34642, S34646, S34071]
proofs: [attacks/round52-first-rungs/65-tau3-four.md]
referees: [attacks/round52-first-rungs/72-referee-65.md]
superseded_by:
tags: [pencil, W-state, structure, entangled-terms]
lean:
statement_sha: 677bf94db008822f
---

## Statement

In the reduced form $U=h\otimes\mathbb C[E]\subset\mathbb C^4_{L'}\otimes\mathbb C^8_{P'}$ of $\tau_3(4)$, with $h=|01\rangle+|10\rangle+|11\rangle$, $E=\{000,100,010,001\}$, $\bar y=y+111$ and $H_d=(E\setminus\{d\})\cup\{\bar d\}$: if $\tau_3(4)=7$, then every element of every minimal family of $U$ either has Schmidt rank $4$ across $L'|P'$ and $P'$-support $H_d$ for some $d\in E$, or has Schmidt rank $2$ and $P'$-support $\{d,d'\}\subseteq E$.

## Description

The reduced form is the odd-string reduction of [[S33920]] on both registers ($y\mapsto(y_1,y_2,y_3)$ on $P$). At a $+1$ step [[S34435]](b) forbids killers of excess $\ge3$. (i) The $P'$-local stabilizers are $Z$-type: $X$-parts $v=d+d'$ give drop-1 projections ([[S34431]]), and $v=111$ gives $\Pi_{X^{111}Z^w}$, which maps $U$ isomorphically onto $h\otimes\mathbb C^4$ of excess $\ge3$ ([[S34640]]). (ii) So supports are affine of dimension $\log_2$ (Schmidt rank) $\le2$; the drop-1 restrictions to the planes $H_d$ exclude supports inside the planes $A_d=H_d^c$, leaving lines $\{d,d'\}$, lines $\{d,\bar d\}$, planes $H_d$ and planes $G_{dd'}=\{d,d',\bar d,\bar d'\}$. (iii) Rule N1: no stabilizer element $R\otimes X^{111}Z^w$ with $R$ of nonzero $X$-part, because some sign makes $\Pi^\varepsilon_Rh$ a qubit of type $(1,2)$ or $(1,-1\pm i)$ and $\Pi^\varepsilon_R\Pi^\delta_{X^{111}Z^w}$ then has image of excess $\ge3$ ([[S34640]]). (iv) Supports whose direction contains $111$ would then have a stabilizer $X$-part $(0,111)$ and no $L'$-direction, which drops the Schmidt rank; this removes $\{d,\bar d\}$ and $G_{dd'}$.

## Evidence

`attacks/round52-first-rungs/65-tau3-four.md`, Lemma 65.3.

## History

- 2026-11-22 created in round 52 by line 65.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/72-referee-65.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
