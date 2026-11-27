---
id: S35616
aliases: [S35616]
kind: conjecture
title: ST - some near-optimal decomposition of D^n_3 gives every covering term a triple whose face has only dense co-covering terms and few sparse blocking traces
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35611, S35613, S35614, S35617, S33281]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, faces, uncertainty-principle, open]
lean:
statement_sha: b1173512696eca62
---

## Statement

There are $\eta>\frac13$, $\gamma<\frac13$, $C\ge1$ and $n_0$ such that for every $n\ge n_0$ there is a decomposition $\delta_{n,3}=\sum_{t\in T}c_tt$ ($c_t\ne0$, odd stabilizer states with support flats $A_t$) with $K=|T|\le C\chi(D^n_3)$ such that for every $s\in T$ with $A_s\cap\Lambda_3\ne\emptyset$ there is $\tau$ with $\mathbf 1_\tau\in A_s$ for which, writing $W=A_s\cap\{x:x_i=1\ \forall i\in\tau\}$: (i) every $t\ne s$ with $\mathbf 1_\tau\in A_t$ has $\dim W-\dim(A_t\cap W)\le\gamma\log_2K$; (ii) at most $K^{1-\eta}$ terms $t$ with $\mathbf 1_\tau\notin A_t$ have $A_t\cap W\ne\emptyset$ and $\dim W-\dim(A_t\cap W)>\gamma\log_2K$.

## Description

The smallest precise statement found in round 53 line 12 that lets the uncertainty face lever [[S35611]] finish: by [[S35617]] it implies [[S35614]] and $\chi(D^n_3)\ge n^{3/(1+3\mu)}$ for every $\mu>\max(1-\eta,\frac{1+\gamma}2)$, at best $n^{6/5-o(1)}$. Its two clauses are the two parts of the obstacle, and both are needed ([[S35613]]): clause (ii) fails for the staircase decomposition of a single weight-3 basis vector, where $n-4$ sparse traces block one face; clause (i) fails for the staircase skeleton, where co-covering flats meet every face in codimension about $n/4$.

Its negation: in every near-optimal decomposition some covering term has, above every one of its triples, a co-covering term meeting its face in codimension $>\gamma\log K$ or more than $K^{1-\eta}$ sparse blocking traces. Neither the junk nor the dimensions of the terms limit these (S35613), so a proof must use values on the traces.

## Evidence

`attacks/round53-pg/12-uncertainty-giant-webs.md`, Sections 2.6 and 3.

## History

- 2026-11-22 created in round 53 by line 12.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
