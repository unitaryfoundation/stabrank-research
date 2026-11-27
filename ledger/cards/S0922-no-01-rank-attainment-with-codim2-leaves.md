---
id: S0922
aliases: [S0922]
kind: theorem
title: no 0/1 rank attainment in same-mode chains with affine or codimension-2 flips and L >= 2 - chi(t) <= M - beta0 - beta'+
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0562, S0920, S0921]
related: [S0670, S0585, S0627, S0663, S0923]
proofs: [attacks/round29-depth/16-zero-one-chains.md]
referees: [attacks/round29-depth/20-referee-16.md, attacks/round36-referee/referee-N60.md]
superseded_by:
tags: [chain, 0/1-target, rank-attaining, exchange, round29]
statement_sha: 613329e269f2a5d5
---

## Statement

Let $V$ be the span of a same-mode sign chain ([[S0920]]) with $L\ge2$ (pieces linearly independent, $M=\dim V$) in which every $q^k_a$, $k\ge1$, is affine or $\epsilon$-matching of codimension $2$ on $T^k_a$ ($(-1)^{q^k_a}=-\epsilon_k$ exactly on a codimension-$2$ subflat). Let $\beta_0$ be the number of level-$0$ blocks and $\beta'_+$ the number of blocks at levels $1\le k\le L-2$ meeting $Z_k$. Then every $t\in V\cap\{0,1\}^{2^n}$ satisfies $\chi(t)\le M-\beta_0-\beta'_+\le M-1$. So no such span is a rank-attaining span of a $0/1$ vector.

## Description

Extends [[S0921]] to chains whose leaves are non-flat ($\mathbf 1_{T\setminus P}$ has rank $2$ while the leaf owns one piece), the one place where the blockwise count of S0921 fails. Proof: group each level-$(L-1)$ block $p$ with its leaf children $b_j=(F_j+c_j)\times L$; $S_j=\mathrm{supp}\,B_{F_j}$ is a flat, so the parent cell $F_j$ together with its leaf costs at most $2$ stabilizer states for every $0/1$ pattern ($\mathbf 1_{S_j}$, $\mathbf 1_{S_j}-\mathbf 1_{N_b}$, $\mathbf 1_{F_j}+\mathbf 1_{N_b}$, $\mathbf 1_{F_j}$, or the leaf alone), plus $\le1$ for the parent's $N$-cell: total $\le2r+1=\mathrm{own}$ of the family. Every block at levels $0..L-2$ meeting $Z$ saves one (S0921's argument; the codimension-$2$ internal case uses $0/1$ values: $\le1+\lfloor r/2\rfloor\le r$). Covers fan chains (route 16 Computation 3.2: two-strand chains whose last internal level fans out into $s$ codimension-$2$ leaves; they keep $a_{\max}=2(L+1)$) for every $s$ and every choice of signs, and route 02's codimension-$2$ chains whenever (iii) holds. At $L=1$ the count gives only $\chi\le M$, but those spans have $a_{\max}\le4$. Where the depth lives in a chain (a parent $\mathbf 1_T$ paired with $u'$, halving through $\mathbf 1_H=\frac12(\mathbf 1_T+\epsilon u')$) is exactly a dimension that a $0/1$ vector cannot use.

## Evidence

- Proof: `attacks/round29-depth/16-zero-one-chains.md` Theorem 3.3 (with Proposition 2.5 and Lemma 3.1).
- Check (S0924): in fan chains ($M=14,22,26$) and in the codimension-$2$ chains satisfying (iii), every $0/1$ vector has an explicit decomposition with fewer than $M$ terms. Without (iii) the theorem does not apply; in one of $23$ such chains ($M=14$, $a_{\max}=4$) two $0/1$ vectors of depth $4$ are not excluded by the explicit decompositions.

## History

- 2026-10-10 created in round 29 by route 16.
- 2026-10-10 refereed Correct after fixes by round 29 route 20 (`attacks/round29-depth/20-referee-16.md` Section 5: grouping into families, the internal codimension-$2$ count, flatness of $\mathrm{supp}\,B_F$ and all eight leaf patterns re-derived). Fix before first build: the hypothesis "(pieces linearly independent, $M=\dim V$)" inserted into the Statement (it was used for $\sum_b\mathrm{own}(b)=\dim V$ and at level $0$, and S0921 already had it). Not covered: chains failing (iii), e.g. the first chain of [[S0642]]. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N60.md`): Correct. Family grouping is a partition of blocks; every $(g,z,\nu)$ pattern costs at most $2$; internal codimension-$2$ blocks have $r_b\ge2$ since $\lvert T\setminus P\rvert=3\lvert P\rvert$; the sum gives $M-\beta_0-\beta'_+$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
