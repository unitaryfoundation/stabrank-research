---
id: S35232
aliases: [S35232]
kind: theorem
title: reduction - the dense layer-3 law DL_3 (S35231) holds iff PG(beta) holds for some beta < 3 (S34739)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35221]
assumes: [S35231]
concludes: [S34739]
related: [S35228, S34740, S35226]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: [attacks/round53-pg/05-referee-01.md]
superseded_by:
tags: [third-layer, support-rank, reduction]
lean:
statement_sha: 3da3224bfdabd3f2
---

## Statement

The statement of [[S35231]] (for some $\eta,\epsilon,c>0$) holds if and only if the statement of [[S34739]] holds for some $\beta<3$. DL$_3$ with $(\eta,\epsilon,c)$ gives $N(K)\le C K^{\max(3/(1+\epsilon),\,3-\eta)}$; PG$(\beta)$ with $\beta<3$ gives DL$_3$ with $\eta=\frac{3-\beta}2$ and $\epsilon=\frac{3-\beta}{2\beta}$.

## Description

The support form gives $S_3(K)\le N(K)\le S_3(2K)$, where $S_3(K)$ is the largest support of a weight-3-supported vector of rank $\le K$. A rank-$K$ vector has $m\le32K$ vertices ([[S35221]]). If it has at least $m^{3-\eta}$ triples, then $K\ge cm^{1+\epsilon}$ and the support is $\le m^3$. Otherwise the support is $<(32K)^{3-\eta}$. Conversely PG$(\beta)$ gives $K\ge(m^{3-\eta}/C)^{1/\beta}$, and $\frac{3-\eta}\beta>1$. `assumes`/`concludes` record the direction DL$_3\Rightarrow$PG; the converse is in the statement. With [[S34740]], DL$_3$ gives a superlinear $\chi(D^n_3)$.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Section 1.6, Theorem 1.8.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
