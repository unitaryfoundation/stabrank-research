---
id: S4525
aliases: [S4525]
kind: proposition
title: a subgroup of Clifford phases whose common one-locus is the origin has size at least 2^ceil(n/2)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S4526, S4520]
proofs: [attacks/round39-fullsupport/L08-note.md]
referees: [attacks/round39-fullsupport/referee-T16.md]
superseded_by:
tags: [barrier, sieve, mu-4, chevalley-warning, round39]
lean:
statement_sha: 6fea0983a433e830
---

## Statement

Let $\Gamma$ be a finite group, under addition mod $4$, of functions $a(x)=m\cdot x+2q(x)$ on $\mathbb F_2^n$ with $a(0)=0$, $q$ of degree at most $2$. If $0$ is the only $x$ with $a(x)\equiv0$ for all $a\in\Gamma$, then $|\Gamma|\ge2^{\lceil n/2\rceil}$.

## Description

$\Gamma\cong\mathbb Z_4^u\times\mathbb Z_2^v$. An order-4 generator gives one linear and one quadratic condition, an order-2 generator one quadratic condition. So Chevalley-Warning needs $3u+2v\ge n$, and $\log_2|\Gamma|=2u+v\ge n/2$. So $\mu_4$ sieves never beat real towers: each $\mathbb Z_4$ generator costs two bits and buys degree 3.

## Evidence

`attacks/round39-fullsupport/L08-note.md`, Proposition 3.1.

## History

- 2026-10-31 created in round 39 by agent L08.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T16.md`): Correct. Chevalley-Warning on $v$ quadrics, $u$ linear forms and $u$ second bits gives $3u+2v\ge n$, hence $2u+v\ge n/2$. Rechecked the second-bit formula and order-2 elements. Tight at $n=3$ with $\Gamma=\langle\lvert x\rvert\ra
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
