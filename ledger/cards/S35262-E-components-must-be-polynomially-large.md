---
id: S35262
aliases: [S35262]
kind: theorem
title: E-components of polynomial size are forced - a decomposition of D^n_3 whose E-components have at most L terms has at least C(n,3)/(384 L^2) terms; at layer 2, at least C(n,2)/(32 L)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S34732, S35470]
assumes: []
concludes: []
related: [S34731, S34730, S34739, S35211, S0622, S1125]
proofs: [attacks/round53-pg/02-support-rank-adversary.md]
referees: [attacks/round53-pg/08-referee-02.md]
superseded_by:
tags: [Dicke, third-layer, second-layer, junk, cancelling-group, restricted-class, lower-bound]
lean:
statement_sha: b70a35d8ff852349
---

## Statement

(a) Let $T$ be a decomposition, or an $M$-decomposition, of $\delta_{n,3}$, and let $L$ be the largest number of terms in an $E$-component of [[S34732]] (terms replaced by their odd parts). Then $|T|\ge\binom n3/(384L^2)$.
(b) Let $T$ be a decomposition of $\delta_{n,2}$ (terms replaced by their even parts) and call $s,s'$ adjacent when their supports share a point of weight $6,10,14,\dots$; if every component has at most $L$ terms then $|T|\ge\binom n2/(32L)$.

## Description

Polynomial form of the bounded-relation-size theorem [[S34731]]. Each component $C$ is a cancelling group ([[S34732]]), so it is nonzero on at most $N(|C|)\le384|C|^3$ triples by [[S35260]], and $\sum_C|C|^3\le L^2|T|$. At layer 2: for even states $s\mathbf 1_{\{|x|\equiv2\ (4)\}}=\frac12(s-S^{\otimes n}s)$, so a component's restriction to weight 2 is a vector of rank $\le2|C|$ supported on weight 2, with at most $8(2|C|)^2$ points; sum over components.

Consequences. Components of size $\le n^{1/2-\epsilon}$ force $|T|\ge c\,n^{2+2\epsilon}$ (superquadratic), and every decomposition of $D^n_3$ with at most $n^{2+\epsilon}$ terms, i.e. every obstruction to [[S0622]] at $k=3$, contains an $E$-component of at least $n^{(1-\epsilon)/2}/48$ terms. At layer 2, components of size $n^{1-\epsilon}$ force $n^{1+\epsilon}/65$ terms, so a linear decomposition of $D^n_2$ has a component holding a constant fraction of its terms. [[S34731]] reached quadratic only for groups of size $\frac13\log n/\log\log n$. Support form: a weight-3 vector with $\chi\le K$ and support $\ge K^{3/2}$ needs an $E$-component of $\ge K^{1/4}/20$ terms. The known tilings ([[S34761]], [[S35120]]) have components inside one tile.

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Theorem 1.9.

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
