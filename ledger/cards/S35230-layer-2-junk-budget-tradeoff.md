---
id: S35230
aliases: [S35230]
kind: theorem
title: layer-2 junk budget - a decomposition of D^n_2 with total junk B on weights 6, 10, ... has binom(n,2) <= (|T|/2)(log2(1 + B/|T|) + 6)^2; junk-free decompositions need binom(n,2)/11 terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0004, S35229]
assumes: []
concludes: []
related: [S34733, S0338, S1125]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: [attacks/round53-pg/05-referee-01.md]
superseded_by:
tags: [Dicke, second-layer, junk, restricted-class]
lean:
statement_sha: 7ca7622819577e12
---

## Statement

Let $\sum_{s\in T}c_ss=\delta_{n,2}$, or more generally let it agree with $\delta_{n,2}$ on $\{x:|x|\equiv2\ (4)\}$. Let $A_s$ be the support of $s$, and $B=\sum_{s\in T}|A_s\cap E^{(2)}|$ with $E^{(2)}=\{x:|x|\equiv2\ (4),\ |x|\ge6\}$. Then $\binom n2\le\frac{|T|}2\big(\log_2(1+B/|T|)+6\big)^2$. If $B=0$, then $|T|\ge\binom n2/11$.

## Description

The layer-2 analogue of [[S34733]]. After the even projection, a covering term has $d_s\le\log_2(1+J_s)+4$ by [[S35229]]. It therefore covers at most $1+d_s+\binom{d_s}2\le\frac12(d_s+2)^2$ pairs. Jensen applies to the concave $(\log_2(1+J)+6)^2$. Polynomial average junk gives $\Omega(n^2/\log^2n)$. A decomposition with $|T|\le n^{2-\gamma}$ must average $2^{\Omega(n^{\gamma/2})}$ junk points per term. Pure counting, no cancellation.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Section 1.1, Theorem 1.2.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
