---
id: S35507
aliases: [S35507]
kind: theorem
title: reduction - RD3 (S35506) with exponent theta gives chi(D^n_3) >= n^(1+2 theta)/(30 C^2), hence the superlinear third layer S33281
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S35500]
assumes: [S35506]
concludes: [S33281]
related: [S35501, S35503, S0622, S35511]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [Dicke, third-layer, dimension, reduction]
lean:
statement_sha: e94dcdeb977165d8
---

## Statement

If [[S35506]] holds with constants $\theta,C$, then $\chi(D^n_3)\ge\frac{n^{1+2\theta}}{30C^2}$ for all large $n$; in particular [[S33281]] holds with every $\epsilon<2\theta$.

## Description

Proof: block dimension reach [[S35500]] for $\delta_{n,3}$ with three blocks of size about $\frac n3$ gives $\sum_s(d_s+2)^2\ge2\lfloor\frac n3\rfloor^3\ge\frac{n^3}{14}$; the hypothesis gives $\sum_s(d_s+2)^2\le2\sum_sd_s^2+8|T|\le|T|(2Cn^{2-2\theta}+8)$; so $|T|\ge\frac{n^{1+2\theta}}{30C}$ and $\chi\ge|T|/C$. The junk form (some $T$ with $|T|\le C\chi$ and average junk $\le2^{n^{1-\theta}}$) gives $\frac{n^{1+2\theta}}{30C}$ directly from [[S35501]].

For $\theta>\frac12$ the same proof gives [[S0622]] at $k=3$ and hence the goal, but then also [[S1125]] by [[S35511]]; the statement S35506 restricts to $\theta\le\frac12$, the window not blocked at layer 2.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.7 (Theorem 1.8).

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
