---
id: S4374
aliases: [S4374]
kind: proposition
title: Pfaffian symbol of a congruence between Clifford phases on a flat
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S3785]
assumes: []
concludes: []
related: [S2465, S2107, S3402, S0940, S0420]
proofs: [attacks/round38-prove/P06-note.md#s2465]
referees: [attacks/round38-prove/referee-Q11.md]
superseded_by:
tags: [round38, single-flat, reed-muller, pfaffian, depth]
lean:
statement_sha: 47db685804fe0479
---

## Statement

Let $\tau_l=i^{\ell_l}(-1)^{q_l}$ be Clifford phases on $A\cong\mathbb F_2^d$, $l\le M$, with $\ell_l$ linear, $q_l$ quadratic, $q_l(0)=0$, and let $\mathcal A_l$ be the polar form of $q_l$. For $x_1,\dots,x_k\in A$ let $E_k(l)\in\mathbb F_2$ be $\mathrm{Pf}(\mathcal A_l(x_i,x_j))_{i,j}$ if $k$ is even and $\sum_j\ell_l(x_j)\mathrm{Pf}(\mathcal A_l(x_i,x_{i'}))_{i,i'\ne j}$ if $k$ is odd, where $\mathrm{Pf}$ is the sum over perfect matchings of the products. Let $z\in R^M$, $I=\{l:z_l\in R^\times\}$, and suppose $\sum_lz_l\tau_l\equiv0\pmod{\varpi^e}$ on $A$, $e\ge1$. Then:

1. $|I|$ is even and $\sum_{l\in I}E_k(l)=0$ for all $1\le k\le e-1$ and all $x_1,\dots,x_k$.
2. If $e\ge3$ and $z_l\equiv\mathbf 1_I(l)+\varpi\mathbf 1_{I'}(l)\pmod{\varpi^2}$ for a set $I'$, then $\bigoplus_{l\in I}q_l=\bigoplus_{l\in I'}\ell_l$. In particular, if $I=\{a,b\}$ then $\tau_b=\tau_a(-1)^\mu$ with $\mu$ linear and vanishing on $\bigcap_l\ker\ell_l$.

## Description

A necessary condition for depth, valid for every $M$. Clause 1 says that the degree-$k$ parts of the multiplicative symbols $\Omega_l=(1+\ell_l)\exp\mathcal A_l$ (divided-power exterior algebra of $A^*$ over $\mathbb F_2$) add up to zero on the unit support of a dual vector of depth $e$, for all $k<e$. So depth at least $3$ needs $\bigoplus_I\ell_l=0$ and $\sum_I\mathcal A_l=0$, and with $\tau_a=1$, $|I|=4$ and real ratios, depth at least $5$ needs $\mathcal A_b\wedge\mathcal A_c=0$. On $V_4$ of S0940 that wedge is $x_0x_1x_2x_3\ne0$, which matches its depth $4$.

Proof of 1: the $k$-th alternating sum of $\tau$ over the cube on $x_1,\dots,x_k$ expands by the shift law of S3785 into terms indexed by a vertex set and a graph covering $[k]$. Only matchings have valuation exactly $k$, and the mod-2 count of matchings on the unmatched vertices is the parity of an involution number, odd only on at most one vertex. Proof of 2: $\tau_l-1\equiv(i-1)\ell_l-2q_l\pmod{\varpi^3}$ and $(i-1)\varpi=-2$.

## Evidence

- `attacks/round38-prove/P06-note.md`, section S2465.

## History

- 2026-10-31 created in round 38 by agent P06.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q11.md`): Correct. Expansion over pairs $(S,G)$ with $S\cup V(G)=[k]$ recomputed, $k=1,2,3$ by hand; involution numbers are even for $s\ge2$. Clause 2 recomputed with $\varpi\eta=-2$ and tested on $(1,(-1)^x,i^x)$. |
- 2026-10-31 Created in round 38: Pfaffian symbol of a congruence, necessary conditions for depth; attacks/round38-prove/P06-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
