---
id: S0564
aliases: [S0564]
kind: computation
title: a_max(V) is not bounded by the rigid sub-spans of V - a 5-dimensional span on 4 qubits with a_max 2 whose rigid ray-spanned sub-spans all have a_max <= 1
status: refereed
priority: archived
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0101, S0120]
related: [S0131, S0426, S0565, S0136]
proofs: [attacks/round28-amax/02-bounds.md]
referees: [attacks/round28-amax/06-referee-r28.md]
superseded_by:
tags: [exact, 2-adic, lattice, rigid, counterexample, computer-assisted]
statement_sha: d47308d00020878f
---

## Statement

There is a stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^4}$ with $\dim V=5$, $|\Sigma(V)|=6$ and $L_V/L_S(V)\cong R/\varpi^2$ (so $a_{\max}(V)=2$) such that every rigid ([[S0120]]) sub-space $W\subseteq V$ spanned by stabilizer rays of $V$ has $a_{\max}(W)\le1$. Hence no inequality $a_{\max}(V)\le\max\{a_{\max}(W):W\subseteq V\text{ rigid, spanned by rays of }V\}$ holds in general.

## Description

Pieces (flat base point $b$, direction basis, $\mathbb Z_4$-linear part $a$, quadratic pairs): $(1001;\{0100,0011\};a=(2,1);\{01\})$, $(0101;\{0101,1011,1000,1100\};a=(3,0,2,0);\{12,13\})$, $(0010;\{0110,0011\};a=(0,1);\{01\})$, $(0010;\{0011,1100,1110,1001\};a=(2,0,2,0);\text{all pairs})$, $(0101;\{0111,0011\};a=(2,0);\emptyset)$, in the encoding of `scripts/r26_04_search.py`. A sub-span spanned by rays of $V$ is rigid iff no further ray of $V$ lies in it (its rays are the rays of $V$ it contains); the $25$ rigid sub-spans of dimensions $2,3,4$ have exponent lists with maximum $1$. So the reduction of [[S0426]] to [[S0131]] cannot go through the rigid sub-spans of $V$; found by a random survey in which $a_{\max}(V)\le\max_W a_{\max}(W)$ holds for all but $3$ of about $520$ non-rigid spans with $a_{\max}>0$ on $4$ and $5$ qubits.

## Evidence

`attacks/round28-amax/02-bounds.md` Computation 4.3; `scripts/r28_02_verify_gap.py` (exact, laptop, prints all rigid sub-spans); survey `scripts/r28_02_rigid_subspans.py 4 5 2000 22 2`, log `attacks/round28-amax/data/r28_02_rigid_subspans_n4_M5.log` (iteration 470).

## History

- 2026-10-06 created and computed in round 28 by route 02.
- 2026-10-07 refereed Correct, round 28 route 06 (`attacks/round28-amax/06-referee-r28.md`): $\Sigma(V)$ ($6$ rays, cross-checked against all $36720$ four-qubit rays), $L_V/L_S\cong R/\varpi^2$ and the $25$ rigid sub-spans ($a_{\max}\le1$) recomputed with independent code (`scripts/r28_06_route02.py gap`).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
