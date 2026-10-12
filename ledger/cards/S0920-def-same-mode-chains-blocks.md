---
id: S0920
aliases: [S0920]
kind: definition
title: same-mode sign chains - blocks, cells, owned pieces, conditions (i) (ii) (iii)
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0562]
related: [S0662, S0921, S0922, S0923, S0640, S0642]
proofs: []
referees: [attacks/round29-depth/20-referee-16.md]
superseded_by:
tags: [definition, chain, 0/1-target, round29]
statement_sha: 5d5acfa142a1606b
---

## Statement

For a sign chain ([[S0562]]) with levels $0,\dots,L$ consider the conditions: (i) for every $k\ge1$ each flat $T^k_a$ of the level-$k$ partition is one of the translates $F^{k-1}_j+c_j$ (so $\epsilon_k$ is constant on $T^k_a$); (ii) for every $k\ge1$ each $q^k_a$ is affine on $T^k_a$; (iii) for every $k<L$ each flat $F^k_j$ of the partition of $Z_k$ lies inside a single $T^k_a$. The chain is *same-mode* if (i) and (iii) hold, and *affine same-mode* if (i), (ii), (iii) hold. The *blocks* are the flats $b=T^k_a\times\{k\}$. A piece is *owned* by the block containing its lowest-level part: $u^0_a,u'^0_a$ and $u'^k_a$ by $T^k_a\times\{k\}$, $B^k_j$ by the level-$k$ block containing $F^k_j$; $\mathrm{own}(b)$ is the number of pieces owned by $b$, so $M=\sum_b\mathrm{own}(b)$. The *cells* of a block at level $k<L$ are the flats $F^k_j\times\{k\}$ inside it and $N\times\{k\}$, $N=T^k_a\setminus Z_k$; at level $L$ they are $(Z_L\cap T^L_a)\times\{L\}$ and $N\times\{L\}$.

## Description

Bookkeeping for the rank counts [[S0921]] and [[S0922]]. Under (i) and (iii) every vector of the chain span is constant on cells, and the blocks form a tree (a level-$k$ block is the child of the cell $F^{k-1}_j$ it is translated from). Two-strand chains ([[S0662]]) are affine same-mode; route 02's half-flip chains (builder `scripts/r29_02_chain.py`, `same`, bias $1$, `fc=21`) satisfy (i) and (ii) by construction and (iii) in $8$ of the $10$ four-level instances checked (S0924), so (iii) is not automatic for them; the dumped witnesses of [[S0640]] at $L=5,6,8$ ($M=22,26,34$) satisfy (i), (ii), (iii) (round 29 route 20, `scripts/r29_20_cond.py`). Route 02's codimension-$2$ chains (`fc=22`) satisfy (i) and often fail (iii); the first chain of [[S0642]] ($M=30$) fails (iii).

## Evidence

- `attacks/round29-depth/16-zero-one-chains.md` Definition 1.1.

## History

- 2026-10-10 created in round 29 by route 16.
- 2026-10-10 refereed by round 29 route 20 (`attacks/round29-depth/20-referee-16.md` Section 2): consistent with S0562, stays `stated` (definition); coverage of the S0640 and S0642 dumps added to the Description.
