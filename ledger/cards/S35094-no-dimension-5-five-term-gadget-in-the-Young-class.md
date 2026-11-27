---
id: S35094
aliases: [S35094]
kind: computation
title: no five-term W-gadget of dimension 5 whose terms are invariant under a Young subgroup with at most three blocks (sizes >= 3, at most one singleton)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33001, S33500, S33501, S33530, S1664]
assumes: []
concludes: []
related: [S33506, S33004, S33504, S33650, S35091]
proofs: [attacks/round52-first-rungs/numerics/NC3-gadgets.md]
referees: [attacks/round52-first-rungs/numerics/NC3-referee.md]
superseded_by:
tags: [W-state, gadget, stability, computation, exact, symmetry]
lean:
statement_sha: 123e3dd542f6490d
---

## Statement

Let $10\le a\le15$ and let $Y=\prod_j\mathrm{Sym}(B_j)$, where the blocks $B_j$ partition $[a]$, there are at most three of them, each has size $\ge3$ except at most one of size $1$. Then no $(a,a-10,5)$-gadget in the sense of [[S33001]] has all five terms $Y$-invariant up to scalars.

## Description

Partial answer to [[S33506]], in a symmetry class that contains every known gadget: the 5-gadget, the $W_4$-block, $\mathbf 1_{O_3}$, and the $(10,2,4)$-gadget [[S33650]]. The same program finds the last as the unique four-term hit for the blocks $5+5$. NC3 file, Section 2. Exported points of such a gadget are unions of blocks of odd size $\ge3$ (a transposition argument with [[S33500]]). So the class is empty unless $a-10$ disjoint such unions exist, and with at most three blocks it is empty for $a=14,15$ and for all but $7+3+3$ and $5+5+3$ at $a=13$. The searched non-empty classes are therefore: all eight partitions for $a=10$ and all ten for $a=11$; seven at $a=12$ ($9+3$, $8+3+1$, $7+5$, $7+4+1$, $6+5+1$, $6+3+3$, $5+4+3$); and two at $a=13$. The largest have about $1300$ invariant states of dimension $\ge5$.

Method: invariant states are functions of the block weights. All invariant stabilizer states of dimension $\ge5$ are enumerated, using line and block-pair prefixes from [[S1664]](a) and [[S0373]] and then an exact stabilizer test of the pull-back. Two pruning methods agree on their counts. 5-subsets spanning $\mathbf 1_{E_a}+\sum\lambda_p\delta_p$ (any weights on the block-fixed odd cells) are found by residue hashing modulo $10^9+9$, which is complete (proof in the file), and every candidate is solved and verified over $\mathbb Z[i]$ on the whole cube.

Proved pruning: no term is constantly $1$ on a block ([[S33500]](iii)); terms are pairwise orthogonal or $|\langle t,t'\rangle|^2=|A\cap A'|$ ([[S33530]](b) on the frame); no two terms are constantly $0$ on the same block (slice identity and $F(3)=2$, [[S33501]]).

The same search with four terms ($8\le a\le12$, without the $F(3)$ pruning) finds no dimension-5 gadget, consistent with [[S33504]]. Not covered: four or more blocks, which every nonempty class at $a=14,15$ needs (the enumeration for $3+3+3+3$ did not finish in 6 minutes); two or more singletons; non-symmetric gadgets. [[S33506]] stays open.

## Evidence

`attacks/round52-first-rungs/numerics/NC3-gadgets.md` Sections 2.1-2.2; `numerics/nc3_young.cpp`; logs `numerics/logs/nc3_young_r5_a10.log`, `nc3_young_r5_a11_12.log`, `nc3_young_r5_a12.log`, `nc3_young_r5_a13_15.log`, `nc3_young_cal_r4.log`, `nc3_young_r4.log`.

## History

- 2026-11-22 created in round 52 by numerics task NC3.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NC3-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
