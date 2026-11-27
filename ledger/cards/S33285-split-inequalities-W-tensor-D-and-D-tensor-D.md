---
id: S33285
aliases: [S33285]
kind: theorem
title: split inequalities - 2 chi(D^n_3) >= chi(W_a (x) D^(n-a)_2) and 3 chi(D^n_4) >= chi(D^a_2 (x) D^(n-a)_2)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0314]
related: [S0320, S0348, S33303, S33306, S33308]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, fourth-layer, split, product]
lean:
statement_sha: 6e4dfe781dd20108
---

## Statement

(1) For $1\le a\le n-2$: $\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)-\chi(D^a_3)$ (with $\chi(D^a_3)=0$ for $a<3$), hence $2\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)$. (2) For $2\le a\le n-2$: $3\chi(D^n_4)\ge\chi(D^a_2\otimes D^{n-a}_2)$.

## Description

With $A$ the first $a$ coordinates and $B$ the rest, the projection $\frac12(1-Z^A)$ maps $\delta_{n,3}$ to $W_A\otimes\delta_{B,2}+\delta_{A,3}\otimes|0_B\rangle$. The projection $\frac12(1+Z^A)$ maps $\delta_{n,4}$ to $\delta_{A,2}\otimes\delta_{B,2}+\delta_{A,4}\otimes|0\rangle+|0\rangle\otimes\delta_{B,4}$. Stabilizer maps do not increase rank, $\chi(u)\le\chi(u+v)+\chi(v)$, and the junk terms have rank at most $\chi(D^n_3)$, resp. $\chi(D^n_4)$, by [[S0314]].

The junk cannot be removed by a $Z$-cut: for $a,n-a\ge3$ no linear form separates $\{|x_A|=1\}$ from $\{|x_A|=3\}$ on the layer. These are the entry points of the product laws MW ([[S33303]], [[S33306]]) and DD ([[S33308]]).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.3 (Lemma 1.3).

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
