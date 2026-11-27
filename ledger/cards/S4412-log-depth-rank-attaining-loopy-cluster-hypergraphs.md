---
id: S4412
aliases: [S4412]
kind: theorem
title: rank-attaining 0/1 targets on loopy cluster hypergraphs without mixed footprints have e(B,t) <= 2 log2 M, with block doubling along levels
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0001, S0100, S2500, S2508, S4190]
assumes: []
concludes: []
related: [S2510, S0925, S2203, S4273, S4272, S2509]
proofs: [attacks/round38-prove/P10-note.md]
referees: [attacks/round38-prove/referee-Q19.md]
superseded_by:
tags: [S0925, loopy-hypergraph, logarithmic-depth-bound, rank-attainment, zero-one-target, round38]
lean:
statement_sha: 71a4b7d49ce09cf5
---

## Statement

Let $\mathfrak H=(\mathcal G,\{B_p\},\{F_b\},\{C_p\})$ be a loopy cluster bridge hypergraph in $\mathbb F_2^n$ (`S2508`), read so that every realised cell inside $N_p$ has at most two pieces, of dimension $M=\sum_pr_p$, and let $t=\sum_{p,j}c_{p,j}s_{p,j}\in V\cap\{0,1\}^{2^n}$ with $\chi(t)=M$. Put $e_p=\max_j(-v_\varpi(c_{p,j}))$. Write $A_{p,j}=\mathrm{supp}\,s_{p,j}$. Assume (NM): if $e_p\ge3$ and $A_{p,j},A_{p,j'}$ ($j,j'\ge2$) meet one child footprint of $p$, then $t$ has the same constant value on the $2$-way cells $\Omega_{\{s_{p,1},s_{p,j}\}}$ and $\Omega_{\{s_{p,1},s_{p,j'}\}}$ of $N_p$. (This is vacuous when all $r_p=2$.) Then:

1. $\mathcal G$ is a rooted forest.
2. If $E:=\max_pe_p\ge3$, there are a root $r$ with $e_r=E$, a subtree $\mathcal T\ni r$ and $L\ge1$ such that, with level the distance from $r$ and $\beta_k$ the number of blocks of level $k$ in $\mathcal T$: blocks of level $<L$ have $e_p\ge3$; some block of level $L$ has $e_p\le2$; each edge $(p,b)$ of $\mathcal T$ with $p$ of level $<L$ has $e_b\ge e_p-2$; and $\beta_k\ge\sum_{i<k}\beta_i$ for $1\le k\le L$.
3. $e^{\min}(V,t)\le e(B,t)\le2\log_2M$.

## Description

Successor of [[S2510]], whose clause 2 is not meaningful as sealed: "propagating" is undefined and $\beta^{\mathrm{nf}}$ needs a constant $n_p$. This card proves the main branch of its clause 3 in the class (NM), so [[S0925]] with $C=2$ for these spans, with no case split on the root.

The proof replaces cell-constancy of [[S2509]], false for $r_p\ge3$, by a sharper local fact: on a block of depth at least $3$ the phase ratio $\lambda$ of the active native piece to the bridge piece is constant on each child footprint, because $a_p(\lambda(x)-\lambda(x'))$ is integral. So depth drops by exactly $v_\varpi(1-\lambda_b)\in\{0,1,2\}$ along an edge, or the child is reset to an integral bridge coefficient ($\lambda_b=1$). The top depth reaches a root by [[S2500]]. Independence of $B$ forces a shallow block in the tree of non-reset edges. Then one regroups only the blocks of level below $k$ and the first pieces of level $k$: each regrouped block costs at most $r_p-1$, each level-$k$ block costs one extra. Nothing is asked of blocks at level $k$, which closes the terminal-block gap of `attacks/round36-referee/referee-N69.md`. Only the block count is used, so no bound on $c^{\mathrm{cut}}$ is needed.

Compare [[S4273]](3), which needs $t$ constant on all of $N_p$, and [[S2203]], whose last bound follows from this card when every $N_p\ne\emptyset$, without its hypothesis on $Z_p$ and despite its open terminal gap. The inequality with $\beta^{\mathrm{nf}}$ in [[S2203]](1) does not follow.

Open: footprints meeting pieces with different cell values, where $\lambda_b=-1$ and $t=1-n_{p,j}$.

## Evidence

`attacks/round38-prove/P10-note.md`, sections S2510 and S4412, Steps 0 to 7, with tests. Needs a referee.

## History

- 2026-10-31 created in round 38 by agent P10 as the successor of S2510.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q19.md`): Correct. Steps 0 to 7 rederived: star of cells, $\lambda$ constant on footprints, $e_b=e_p-\delta_b$, independence forces a shallow block, identity (3) pointwise, cost $r_p-1$ per block. Constant 2 tight at $M=2$. |
- 2026-10-31 Created in round 38 as successor of S2510: rank-attaining loopy hypergraphs without mixed footprints have $e(B,t)\le2\log_2M$; see attacks/round38-prove/P10-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
