---
id: S35504
aliases: [S35504]
kind: proposition
title: block counts for W_a (x) W_b (x) W_c - sum of (d_1 + 1) >= a gamma(b,c), sum of (d_12 + 2)^2 >= 4 a b ceil(c/2) independently of gamma, exact for product decompositions with d_12 <= 2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0030, S0301, S34733, S35500]
assumes: []
concludes: []
related: [S34138, S34130, S35263, S0319, S35501, S35510, S35512]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [W-state, third-layer, support-rank, dimension, lower-bound]
lean:
statement_sha: ce84d2295f53766a
---

## Statement

Let $\psi=W_a\otimes W_b\otimes W_c$ on disjoint blocks $B_1,B_2,B_3$, and let $T$ be a finite set of stabilizer states with $\psi\in\operatorname{span}T$. For $s\in T$ let $d_1(s)$ and $d_{12}(s)$ be the dimensions of the coordinate projections of $\mathrm{supp}\,s$ to $B_1$ and to $B_1\cup B_2$. Then
(a) $\sum_{s\in T}(d_1(s)+1)\ge a\,\gamma(b,c)$, where $\gamma(b,c)=\chi(W_b\otimes W_c)$;
(b) $\sum_{s\in T}(d_{12}(s)+2)^2\ge4ab\lceil c/2\rceil$;
(c) $|T|\big(\log_2(1+B/|T|)+7\big)^2\ge abc$, where $B=\sum_{s\in T}|\mathrm{supp}\,s\cap\{x:|x|\equiv3\ (4),\ |x|\ge7\}|$;
(d) if $a,b$ are even and $d_{12}(s)\le2$ for all $s\in T$, then $|T|\ge\frac a2\frac b2\lceil\frac c2\rceil$, which the product of pair decompositions attains.

## Description

Test case for the link-and-activity mechanism at layer 3 (round 53, line 09). (a) is the link count: $\langle e_i|_{B_1}\psi=W_b\otimes W_c$, so the whole block may be fixed and activity becomes $d_1+1$; it is the only count that sees $\gamma$. (b) fixes $B_1$ and $B_2$ to weight-one patterns, leaving $W_c$ ([[S35500]] with the natural partition); it uses no layer-2 rank, so its output is the same whether $\gamma(m,m)$ is linear or quadratic, and it beats (a) for terms of dimension $o(m)$ when $\gamma(m,m)=O(m)$. (c) is the junk form ([[S35501]] proof with the natural partition). (d): a term with $d_{12}\le2$ realises at most $4$ patterns.

Readings: a decomposition of $W_m^{\otimes3}$ with $|T|\le Cm$ has RMS of $d_{12}+2$ at least $m\sqrt{2/C}$ and average log-junk at least $m/\sqrt C-7$. The product sieve $\prod_b\frac12(\mathbf 1_{\mathrm{Odd}_b}-i\,i^{|x_b|}\mathbf 1_{\mathrm{Odd}_b})$ (8 terms of dimension $a+b+c-3$) satisfies (a)-(c) with room, so these counts cannot decide [[S34138]] without information on the cancellation of its junk.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.5.

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
