---
id: S34740
aliases: [S34740]
kind: theorem
title: reduction - PG(beta), N(K) <= C_0 K^beta, implies chi(D^n_3) >= (binom(n,3)/C_0)^(1/beta); beta < 3 is superlinear, beta = 3/2 gives the quadratic third layer and chi(T^M) = Omega(M^2)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0302]
assumes: [S34739]
concludes: [S33281]
related: [S34730, S34736, S34737, S34554, S0351]
proofs: [attacks/round52-first-rungs/68-bounded-E-multiplicity.md]
referees: [attacks/round52-first-rungs/71-referee-68.md]
superseded_by:
tags: [Dicke, third-layer, T-state, reduction]
lean:
statement_sha: 49b0ffe373bb4de6
---

## Statement

If the function $N(K)$ of [[S34739]] satisfies $N(K)\le C_0K^\beta$ for all $K$, then $\chi(D^n_3)\ge(\binom n3/C_0)^{1/\beta}$ for all $n\ge3$. If $\beta\le\frac32$, then moreover $\chi(T^{\otimes M})\ge cM^2$ for a constant $c>0$ and all large $M$.

## Description

Proof. An optimal decomposition $T$ of $\delta_{n,3}$ vanishes on the weights $7,11,\dots$ and is nonzero (equal to $1$) at all $\binom n3$ triples. It is therefore one cancelling group with $|T|$ terms, and $\binom n3\le N(|T|)\le C_0|T|^\beta$. Transfer: with $n=\lfloor M/4\rfloor+1$, $\chi(D^n_3)\le\chi(T^{\otimes(4n-4)})\le\chi(T^{\otimes M})$ ([[S0302]] and monotonicity in $M$).

The reduction is immediate. Its point is the bookkeeping of line 68. The classes "groups of at most $K$ terms" (cubic by [[S34731]]) and "$E$-multiplicity at most $K$" ([[S34736]], [[S34737]]) are the general problem cut off at $K$, and the general problem is $K=|T|$. So any proof must give polynomial control of $N$. The known $K^{O(K)}$ of [[S34730]] gives only a $\log n/\log\log n$ bound.

## Evidence

`attacks/round52-first-rungs/68-bounded-E-multiplicity.md`, Section 1.6 (Proposition 1.8).

## History

- 2026-11-22 created in round 52 by line 68.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/71-referee-68.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): [[S34739]] is deprecated, so this reduction no longer bears on an open card.
