---
id: S32960
aliases: [S32960]
kind: lemma
title: row step for every a - gamma(a,b) >= gamma(a,b-2) + 1 for a >= 1, b >= 2; a cell gamma(a,b0) >= (a+b0)/2 + t transports to chi(D^n_2) >= n/2 + t for n = a+b0 mod 2
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0320, S0363, S0364]
related: [S0366, S32860, S0350]
proofs: [attacks/round52-first-rungs/03-d2-slope.md, attacks/round52-first-rungs/07-referee-03.md]
referees: []
superseded_by:
tags: [W-product, Dicke, second-layer, lower-bound]
lean:
statement_sha: 4dbf1f023f8897b9
---

## Statement

For all integers $a\ge1$ and $b\ge2$, $\gamma(a,b)\ge\gamma(a,b-2)+1$, with $\gamma(a,0)=0$. Consequently, if $a,b_0\ge1$ and $\gamma(a,b_0)\ge\frac{a+b_0}2+t$ for a real $t$, then $\chi(D^n_2)\ge\frac n2+t$ for every $n\ge a+b_0$ with $n\equiv a+b_0\pmod2$.

## Description

Split off from the Remark after Theorem A of the route file ([[S32860]], Description), where it was stated for every $a$ but carded only through [[S0366]], which is the case $a=3$. Proof: let $T$ be an optimal decomposition of $\psi_{a,b}$. By [[S0364]] some triple $(u,v,\epsilon)$ with $|u_R|\ge2$ has drop at least $1$ on $T$. By [[S0363]] with the roles of $L$ and $R$ exchanged (hypotheses $b\ge2$, $a\ge1$), that drop is at most $|T|-\gamma(a,b-2)$. So $\gamma(a,b)-\gamma(a,b-2)\ge1$. Transport: $\gamma(a,b_0+2j)\ge\gamma(a,b_0)+j$, and [[S0320]] gives $\chi(D^n_2)\ge\gamma(a,n-a)$ with $n=a+b_0+2j$.

Known cells give $t\le1$, attained at $\gamma(3,5)=5$ ([[S0323]]); that cell gives [[S32860]]. Each fixed cell transports a fixed gain. An excess $\chi(D^n_2)-\frac n2\to\infty$ through this lemma would need cells with $\gamma(a,b)-\frac{a+b}2$ unbounded.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Section 1.1 (Remark); referee check `attacks/round52-first-rungs/07-referee-03.md`, Section 1.1, item 2.

## History

- 2026-11-21 created in round 52 by referee line 07 as a split-off of the Remark of line 03 (prover: line 03; checked by line 07).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
