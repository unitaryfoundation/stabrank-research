---
id: S0921
aliases: [S0921]
kind: theorem
title: unit-supported vectors never attain rank in affine same-mode chain spans - chi(t) <= M - beta0 - beta+; two-strand chains chi(t) <= (M+4)/2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0562, S0662, S0920]
related: [S0663, S0670, S0585, S0627, S0922, S0380]
proofs: [attacks/round29-depth/16-zero-one-chains.md]
referees: [attacks/round29-depth/20-referee-16.md, attacks/round36-referee/referee-N60.md]
superseded_by:
tags: [chain, 0/1-target, rank-attaining, exchange, round29]
statement_sha: f7bcdaa22df83c3c
---

## Statement

Let $V$ be the span of an affine same-mode sign chain ([[S0920]]) with $L\ge1$ and $M=\dim V$ (pieces linearly independent). Let $\beta_0$ be the number of level-$0$ blocks and $\beta_+$ the number of blocks at levels $1\le k\le L-1$ meeting $Z_k$. Then every $t\in V$ with values in $\mu_4\cup\{0\}$ satisfies $\chi(t)\le M-\beta_0-\beta_+\le M-1$; so $V$ is not a rank-attaining span of any unit-supported vector. For a two-strand chain ([[S0662]]), $\chi(t)\le2L+3=(M+4)/2$, and $\chi(t)\le2L+2$ if $t$ is $0/1$.

## Description

Answers the chain form of [[S0670]] negatively for the spans of [[S0663]] and for route 02's half-flip chains whenever condition (iii) of [[S0920]] holds (it does for the dumped [[S0640]] witnesses at $L=5,6,8$; it is not automatic): their deep $0/1$ vectors exist ($t_L$, and many others of every depth $0,2,\dots,2L+2$) but have rank at most about half the dimension, so the depth of these spans never reaches $A_{01}$ ([[S0585]]). Proof: $\chi(t)\le\sum_b\chi(t\mathbf 1_b)$ over the disjoint flat blocks; on an affine block a unit-valued function on two complementary hyperplane cosets is one stabilizer state ($h\,i^{j\ell}\mathbf 1_T$), while the span spends two dimensions there ($\mathbf 1_T$ from the parent protrusion and $u'_b$); at level $0$ any vector costs one less than the owned pieces (match $u^0,u'^0$ to two cell values). The generic integral targets of [[S0380]] escape because their values on final blocks are not in a ratio from $\mu_4$. The rank count, not any depth argument, is what excludes $0/1$ targets.

## Evidence

- Proof: `attacks/round29-depth/16-zero-one-chains.md` Lemma 2.1, Theorem 2.2.
- Check (S0924): all $0/1$ vectors of two-strand chains $L=1..4$ have block bound $\le2L+2$; half-flip chains $M=14$: $\le8<9$.

## History

- 2026-10-10 created in round 29 by route 16.
- 2026-10-10 refereed Correct by round 29 route 20 (`attacks/round29-depth/20-referee-16.md` Section 3: block restriction, Lemma 2.1, cases (a) to (c) and the two-strand $0/1$ count re-derived; independent exact check of all $0/1$ vectors of the explicit two-strand chains $L=1,2,3$, `scripts/r29_20_ref.py`, max block bound $2L+2$). The two-strand bounds hold for every two-strand chain, degenerate or not. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N60.md`): Correct. Blockwise count rechecked clause by clause: Lemma 2.1, cases (a), (b), (c), $M=\sum_b\mathrm{own}(b)$, the two-strand count, and all eight $0/1$ patterns at level $0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
