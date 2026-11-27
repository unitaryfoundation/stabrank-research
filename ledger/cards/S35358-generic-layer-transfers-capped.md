---
id: S35358
aliases: [S35358]
kind: proposition
title: barrier - coordinate-deletion certificates give at most n-k+1 on D^n_k, and the slice chi(D^n_3) >= chi(D^(n-1)_2) cannot carry more than a quadratic bound to layer 3
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0031]
assumes: []
concludes: []
related: [S35342, S35357, S35355, S0338, S35211, S0622]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, barrier, ladder, transfer, projection-separation]
lean:
statement_sha: 39258756d79f6a90
---

## Statement

(a) Call a deletion certificate a lower bound on $\chi$ obtained from the dichotomy of [[S0031]] by the recursion "kill a term with a Pauli projector of nonzero $X$-part $u$, then fix to $0$ a nonempty set of coordinates of $u$", with a potential that depends only on the weight-$k$ support and vanishes when it is empty, valid for every choice of $u\ne0$ at every step. Every deletion certificate for $\chi(D^n_k)$ is at most $n-k+1$.
(b) The inequality $\chi(D^n_3)\ge\chi(D^{n-1}_2)$ gives at most $\binom{n-1}2$; even with $\chi(D^n_2)=\Omega(n^2)$ ([[S0338]]) it yields only $\chi(D^n_3)=\Omega(n^2)$, the boundary exponent $\beta=\frac32$ of [[S35211]], and never [[S0622]] at $k=3$.

## Description

(a) With $u=e_j$ at each step, only $j$ can be fixed, and the weight-$k$ part of the new vector is $\frac12D^{n'-1}_k$ on the remaining coordinates; after $n-k+1$ steps it is empty, and each step adds at most one. This is the support-language form of the known cap of S0031 ("one term per step", linear for $D^n_2$), and it shows that the rung $\beta_k\le k$ of [[S35342]] is all the deletion method can give. Averaging over coordinates adds nothing by itself ($\sum_j\deg(j)=(k+1)|H|$), restrictions to faces are iterated slices, and random restrictions remove only terms all of whose points are heavy. (b) $\chi(D^{n-1}_2)\le\binom{n-1}2$ by its points. So any superquadratic layer-3 bound must use more than the layer-2 slices of $D^n_3$, e.g. an activity input ([[S35355]]).

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.6 (Proposition 1.12).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
