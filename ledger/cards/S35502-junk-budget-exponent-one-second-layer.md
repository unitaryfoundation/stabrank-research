---
id: S35502
aliases: [S35502]
kind: theorem
title: junk budget one power lower at the second layer - binom(n,2) <= 8|T|(log2(1 + B2/|T|) + 5), and decompositions of D^n_2 have sum of (d_s + 1) >= (n^2 - 1)/8
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35500]
assumes: []
concludes: []
related: [S35305, S35229, S35230, S32863, S1125, S35501]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [Dicke, second-layer, junk, dimension, restricted-class, counting]
lean:
statement_sha: 18a30575d30d4419
---

## Statement

Let $E^{(2)}=\{x\in\mathbb F_2^n:|x|\equiv2\ (4),\ |x|\ge6\}$. (a) If $T$ is a finite set of stabilizer states and $f=\sum_{s\in T}c_ss$ vanishes on $E^{(2)}$, then $Y=\{y:|y|=2,\ f(y)\ne0\}$ satisfies $|Y|\le8|T|\big(\log_2(1+B^{(2)}/|T|)+5\big)$ with $B^{(2)}=\sum_{s\in T}|\mathrm{supp}\,s\cap E^{(2)}|$. (b) Every finite set $T$ of stabilizer states with $\delta_{n,2}\in\operatorname{span}T$ satisfies $\sum_{s\in T}(\dim\mathrm{supp}\,s+1)\ge\lfloor\frac n2\rfloor\lceil\frac12\lceil\frac n2\rceil\rceil\ge\frac{n^2-1}8$.

## Description

Layer-2 companion of [[S35501]]. (b) is [[S35500]] at $k=2$ with blocks of sizes $\lfloor n/2\rfloor$, $\lceil n/2\rceil$: fixing the first block to $e_i$ leaves $W_{\lceil n/2\rceil}$, and a flat of dimension $d$ projects onto at most $d+1$ weight-one points of a block. (a): even projection, sieve $s\mathbf 1_{\{|x|\equiv2\,(4)\}}=\frac12(s-S^{\otimes n}s)$, [[S35500]], and $d_s\le\log_2(1+J_s)+4$ for even terms meeting $\{|x|\equiv2\ (4)\}$ (quadratic-form count above a covered pair, as in line 01 Lemma 1.1, or the Reed-Muller bound when no weight-2 point is present).

Readings. Exponent $1$ in the log-junk, against $2$ in the covering budgets (line 01 Theorem 1.2, line 03 Lemma B). A decomposition of $\delta_{n,2}$ with $|T|\le Cn$ has average dimension $\ge\frac n{8C}-2$ and average log-junk $\ge\frac n{16C}(1-o(1))-5$; average junk $2^{n^{1-\theta}}$ forces $|T|\ge cn^{1+\theta}$. A class result: it says nothing about [[S1125]] for general decompositions, which may have exponential junk.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Sections 1.2 (Corollary 1.3(a)) and 1.3 (Theorem 1.5).

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
