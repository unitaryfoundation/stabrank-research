---
id: S35509
aliases: [S35509]
kind: theorem
title: reduction - DD3 (S35508) gives the dense law DL3 (S35231) with exponent 2 theta - eta, hence PG(beta) for some beta < 3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35500]
assumes: [S35508]
concludes: [S35231]
related: [S35232, S34739, S35507]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [third-layer, support-rank, dimension, reduction]
lean:
statement_sha: 9b028d92f73e1f2d
---

## Statement

If [[S35508]] holds with constants $\eta,\theta,C$, then every nonzero vector supported on the weight-3 layer with $m$ vertices and at least $m^{3-\eta}$ triples in its support has $\chi\ge m^{1+2\theta-\eta}/(5C^2)$ for large $m$; that is, [[S35231]] holds with exponent $2\theta-\eta>0$.

## Description

Proof: block dimension reach [[S35500]] gives $m^{3-\eta}\le|H|\le\frac94\sum_s(d_s+2)^2\le\frac94|T|(2Cm^{2-2\theta}+8)\le5C^2\chi(g)\,m^{2-2\theta}$ for large $m$. With [[S35232]] this is PG$(\beta)$ for some $\beta<3$, the polynomial group lemma below the trivial exponent ([[S34739]]).

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.7 (Theorem 1.9).

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
