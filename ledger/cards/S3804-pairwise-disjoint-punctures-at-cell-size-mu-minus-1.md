---
id: S3804
aliases: [S3804]
kind: proposition
title: punctures of a cell of size mu - 1 are pairwise disjoint, with Kraft sum below 1 on the hull
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2100, S3801, S3802]
assumes: []
concludes: []
related: [S2484, S2801, S2804]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md, attacks/round35-repair/W2-B-note.md#n1]
referees: [attacks/round37-referee/referee-R10.md]
superseded_by:
tags: [cells, kraft-sum-rule, multiplicity, round35]
lean:
statement_sha: bd8208953153b6ee
---

## Statement

In the notation of [[S2100]] and [[S3801]], let $T$ be realised with $|T|=\mu-1$ and $\max_{x\in A_T}|T(x)|\le\mu$. Then the non-empty punctures $B_l$ ($l\notin T$) are pairwise disjoint; every two of them with $l_1\ne l_2$ satisfy $\mathrm{dir}(B_{l_1})+\mathrm{dir}(B_{l_2})\subsetneq\mathrm{dir}(A_T)$; and on $F_*=\mathrm{aff}_{\mathbb F_2}(\Omega_T)$
$$\sum_{l\notin T:\ B_l\cap F_*\ne\emptyset}2^{-c^*_l}=1-\frac{|\Omega_T|}{|F_*|}<1,$$
with at most three active punctures of codimension $2$ in $F_*$ and none of codimension $1$.

## Description

[[S2484]](3), true as sealed; it needs its own card because the root carries false clauses. The route proves everything but the direction clause, which is in the note.

Proof. A point of $B_{l_1}\cap B_{l_2}$ with $l_1\ne l_2$ would have $|T(x)|\ge\mu+1$. Hence every $x\in F_*\setminus\Omega_T$ has $|T(x)|-|T|=1$ and [[S3802]] with $F=F_*$ gives the equality; the codimension claims follow from [[S3801]] and the bound $<1$.

## Evidence

- `attacks/round31-argon/10-punctured-cell-l2-kraft.md`, Theorem 4.1(3) and its proof.
- `attacks/round35-repair/W2-B-note.md`, N1; `attacks/round35-repair/referee-R03.md`, S2484.

## History

- 2026-10-30 created in round 35 by agent W2-B as a successor of S2484, clause 3.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R10.md`): Correct. Disjointness by counting; direction clause by note N1; $|T(x)|-|T|=1$ off $\Omega_T$ gives the equality via S3802 with $F=F_*$; codimensions by S3801 and sum $<1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
