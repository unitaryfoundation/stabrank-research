---
id: S35544
aliases: [S35544]
kind: proposition
title: profile of decompositions of W_m (x) W_m (x) W_m - link and coverage counts, reach costs junk, three-block Warning junk lemma 2^(d-9) - 1, polynomial junk forces m^3/polylog terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0316, S0317]
assumes: []
concludes: []
related: [S34138, S34131, S35540]
proofs: [attacks/round53-pg/10-triple-product.md]
referees: [attacks/round53-pg/14-referee-10.md]
superseded_by:
tags: [W-state, product, junk, third-layer, class-bound]
lean:
statement_sha: f423cdf8aa8c6a4d
---

## Statement

Let $W_m^{\otimes3}=\sum_{s\in T}c_ss$ on blocks $B_1,B_2,B_3$, every term of odd weight in every block, with support flats $A_s$ of dimension $d_s$, and let $u_b(s)$ be the number of weight-one strings of block $b$ in the projection $\pi_b(A_s)$. Then:

(a) $\sum_{s\in T}u_b(s)\ge m\,\chi(W_m\otimes W_m)\ge m(m-1)$ for each $b$;

(b) $\sum_s|A_s\cap\Lambda_1^3|\ge m^3$, with $|A_s\cap\Lambda_1^3|\le\min\big(u_1(s)u_2(s)u_3(s),\sum_{j\le3}\binom{d_s}j\big)$;

(c) $\pi_b(A_s)$ contains at least $2^{u-2}-2^{u/2-1}-u$ strings of weight in $\{5,9,13,\dots\}$, $u=u_b(s)$;

(d) if $s$ covers $p\in\Lambda_1^3$, then $A_s$ contains at least $2^{d_s-9}-1$ points other than $p$ whose three block weights are all $\equiv1\pmod4$, none in $\Lambda_1^3$;

(e) if $|T|\le Km$, then for each $b$ at least $\frac{m-1}2$ terms have $u_b(s)\ge\frac{m-1}{2K}$;

(f) if every term has at most $B_0$ points with all block weights $\equiv1\pmod4$ outside $\Lambda_1^3$, then $|T|\ge m^3/\sum_{j\le3}\binom{D}{j}$ with $D=\lfloor\log_2(B_0+1)\rfloor+9$.

## Description

(a) is link counting: $\langle e_v|_{B_b}$ keeps exactly the terms with $v$ in the block-$b$ reach and leaves a decomposition of $W_m\otimes W_m$; $\gamma(m,m)\ge m-1$ by [[S0317]]. (b) uses the information-set projection of a flat. (c) counts subsets of size $\equiv1\ (4)$ by the roots-of-unity filter. (d) is the three-block analogue of [[S34131]]: on the subspace $V_p$ of directions vanishing at the coordinates of $p$ ($\dim\ge d_s-3$), the three block forms $|v_b|/2\bmod2$ are quadratic, and Warning's second theorem gives at least $2^{\dim V_p-6}$ common zeros. (e) and (f) follow by averaging. Reading: a decomposition with $m^{1+o(1)}$ terms needs, in each block, $\Omega(m)$ terms of reach $m^{1-o(1)}$ with $2^{m^{1-o(1)}}$ heavy junk strings there, and terms of dimension $m^{2/3-o(1)}$; polynomial junk per term forces $\Omega(m^3/\log^3m)$ terms. By S35540 only the part of this junk in the all-heavy corner must be paid for beyond $O(\gamma(m,m)+m)$ terms.

## Evidence

`attacks/round53-pg/10-triple-product.md`, Proposition 1.6.

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/14-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
