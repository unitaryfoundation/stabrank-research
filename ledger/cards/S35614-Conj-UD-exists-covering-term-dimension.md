---
id: S35614
aliases: [S35614]
kind: conjecture
title: UD-exists - some near-optimal decomposition of D^n_3 has every triple-covering term of dimension at most C K^mu, mu < 2/3
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33281, S35615, S35616, S35617, S35610, S35506, S35507, S35500]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, dimension, normal-form, open]
lean:
statement_sha: 00adf623bd946b0a
---

## Statement

There are $\mu<\frac23$, $C\ge1$ and $n_0$ such that for every $n\ge n_0$ there is a decomposition $\delta_{n,3}=\sum_{t\in T}c_tt$ ($c_t\ne0$, stabilizer states $t$) with $K=|T|\le C\chi(D^n_3)$ in which every $t$ whose support contains a weight-3 string satisfies $\dim(\operatorname{supp}t\cap\mathrm{Odd})\le CK^\mu$.

## Description

The existential, padding-proof form of the wave-3 face-dimension target UD (the universal form is equivalent to $\chi(D^n_3)=\Omega(n^2/\log n)$, [[S35610]]). By [[S35615]] it gives $\chi(D^n_3)\ge c\,n^{3/(1+3\mu)}$, superlinear ([[S33281]]); $\mu=\frac12$ gives $n^{6/5}$. It constrains only the covering terms, so it is fed by the covering count (triples in a $d$-flat $\le\beta(d)$), not by the block dimension reach [[S35500]], which needs all terms; the all-term rms version with any exponent $<1$ is the $K$-form of [[S35506]]/[[S35507]]. It suffices that the stated bound holds for a set of covering terms whose supports contain half of the triples. Implied by the face statement [[S35616]] ([[S35617]]).

## Evidence

`attacks/round53-pg/12-uncertainty-giant-webs.md`, Section 2.6.

## History

- 2026-11-22 created in round 53 by line 12.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
