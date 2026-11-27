---
id: S34821
aliases: [S34821]
kind: theorem
title: reduction - LG with constants C_0 K^alpha implies N(K) <= C_0 K^(1+alpha), i.e. PG(1+alpha); with S34740 this gives chi(D^n_3) >= (binom(n,3)/C_0)^(1/(1+alpha))
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: [S34820]
concludes: [S34739]
related: [S34736, S34737, S34740, S34730, S33281]
proofs: [attacks/round52-first-rungs/71-referee-68.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, junk, reduction, restricted-class]
lean:
statement_sha: 827b45201a9ffe24
---

## Statement

Let $N(K)$ be as in [[S34739]]. If the property of [[S34820]] holds with constants $\alpha$ and $C_0$, then $N(K)\le C_0K^{1+\alpha}$ for every $K\ge1$. In particular, if $\alpha<2$ then [[S34739]] holds with $\beta=1+\alpha<3$.

## Description

Proof. Let $G$ be a set of at most $K$ stabilizer states with $\sum_{s\in G}c_ss=0$ on $E_n$. Every point of $E_n$ lies in at most $|G|\le K$ supports, so [[S34820]] applies with multiplicity bound $K$, and $\sum_sc_ss$ is nonzero at no more than $C_0K^\alpha|G|\le C_0K^{1+\alpha}$ weight-3 points. Take the supremum over $n$ and $G$. $\square$

With [[S34740]]: $\chi(D^n_3)\ge(\binom n3/C_0)^{1/(1+\alpha)}$, superlinear ([[S33281]]) for $\alpha<2$ and quadratic for $\alpha\le\frac12$. This is the same exponent as S34737(b), so S34737(b) is the composite S34820 $\Rightarrow$ S34739 $\Rightarrow$ S33281, and S34737 should not list S33281 under `concludes` (its `assumes` S34736 carries no growth condition on $C(K)$).

The converse fails in general: PG$(\beta)$ bounds groups by their size, not by their multiplicity, so it says nothing about large groups of small multiplicity such as the star of [[S34734]].

## Evidence

`attacks/round52-first-rungs/71-referee-68.md`, Section 1.5.

## History

- 2026-11-22 created in round 52 by referee line 71.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
