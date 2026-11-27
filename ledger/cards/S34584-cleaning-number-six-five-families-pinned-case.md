---
id: S34584
aliases: [S34584]
kind: lemma
title: shape of a 5-term cleaning family at mu = 6 - disjoint constant-coordinate sets, weight-5 coverage classes, parity, and at most one (4,1,1) flat when every term has a private point
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S33890, S34580, S34581, S34582]
assumes: []
concludes: []
related: [S34583, S34585]
proofs: [attacks/round52-first-rungs/63-window-charge-rho.md]
referees: [attacks/round52-first-rungs/70-referee-63.md]
superseded_by:
tags: [restricted-class, cleaning, small-values, parity]
lean:
statement_sha: 5d0b12736343d701
---

## Statement

Let $\mathcal C$ be $5$ stabilizer states supported in the odd vectors $O_6$ of $\mathbb F_2^6$, avoiding the units, whose span contains $\mathbf 1_{J_6}$. For each coordinate $d$, at most one support has $y_d\equiv1$ and at most one has $y_d\equiv0$, and at least three supports are non-constant in $y_d$. If every element of $\mathcal C$ has a point of $J_6$ lying in no other support, then every point of $J_6$ lies in an odd number of supports, some element of $\mathcal C$ has a support of at most $2$ points, and at most one support is a flat $\{y\in O_6:y_e=y_f=1\}$.

## Description

From [[S34582]](a) with $\rho(5)=4$; the classification of unit-avoiding flats through the weight-5 points $\mathbf 1+e_a$ (at most $4$ of them; $4$ only for $\{y_e=y_f=1\}$, $3$ only for a 2-flat $Q_A$); parity from the unit normalisation of [[S33890]] and an $\mathbb F_2$ count of points with $y_i=0$ ($|J_5|=11$ odd). Two flats $\{y_5=y_6=1\}$, $\{y_1=y_2=1\}$ would force cleaners through $\mathbf 1+e_3$ and $\mathbf 1+e_4$ of a rigid shape and a fifth cleaner $\{T,T^c\}$, which together cover at most $10$ of the $12$ remaining weight-3 points. What is left for $\rho(6)=6$ is [[S34585]].

## Evidence

`attacks/round52-first-rungs/63-window-charge-rho.md`, Section 1.4 (Lemma 1.5, Proposition 1.6).

## History

- 2026-11-22 created in round 52 by line 63.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/70-referee-63.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
