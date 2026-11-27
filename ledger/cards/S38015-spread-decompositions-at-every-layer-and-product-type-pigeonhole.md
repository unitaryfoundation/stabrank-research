---
id: S38015
aliases: [S38015]
kind: proposition
title: spread decompositions at every layer - W_m^(x)k, m = 2^r, in (m/2)^k disjoint product terms with every single-block Pauli projector dropping at most (m/2)^(k-2); product-type optimal decompositions at layer k have a move killing m^(k-2)/2^(k+2); the universal-sharing barrier is a layer <= 3 phenomenon
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337, S37940]
assumes: []
concludes: []
related: [S37946, S37783, S37884, S38011, S38012, S37942, S0339]
proofs: [attacks/round57-layer-three/11-layer-induction.md]
referees: [attacks/round57-layer-three/16-referee-11.md]
superseded_by:
tags: [W-state, product, construction, sharing, barrier, layer-induction]
lean:
statement_sha: 549a1475f38133b9
---

## Statement

(a) Let $r\ge3$, $m=2^r$, $G=\mathbb F_2^r$, $\{s_l,s_l+d_l\}$ ($1\le l\le m/2$) the pairs of [[S37940]] (a partition of $G$ with pairwise distinct $d_l$), and $\pi_{y+\langle d\rangle}=|e_y\rangle+|e_{y+d}\rangle$. For every $k\ge2$,
$$W_m^{\otimes k}=\sum_{l}\ \sum_{(x_1,\dots,x_{k-1})\in(G/\langle d_l\rangle)^{k-1}}\pi_{x_1}\otimes\cdots\otimes\pi_{x_{k-1}}\otimes\pi_{s_l+x_1+\cdots+x_{k-1}+\langle d_l\rangle},$$
a sum of $(m/2)^k$ product stabilizer states with pairwise disjoint supports in which every pair of every block occurs in exactly $0$ or $(m/2)^{k-2}$ terms. For every Hermitian Pauli $Q$ whose $X$-part has two ones in one block and $\epsilon=\pm1$, the drop $|T|-\dim\operatorname{span}\{\frac12(I+\epsilon Q)t\}$ on this decomposition $T$ is at most $(m/2)^{k-2}$, with equality for $Q=X_iX_j$, $\epsilon=-1$, $\{i,j\}$ a used pair.
(b) Let $T$ be a decomposition of $W_{a_1}\otimes\cdots\otimes W_{a_k}$ in which every term is a tensor product over the blocks of phased pairs $|e_z\rangle+\omega|e_{z'}\rangle$ ($z\ne z'$, $\omega\in\{\pm1,\pm i\}$) and computational basis states. For every block $\beta$ some Hermitian Pauli with exactly two $X$-ones, both in $\beta$, fixes at least $\big(\prod_ba_b/2^{k-1}-|T|\big)/(2a_\beta^2)$ terms. In particular, if $a_1=\dots=a_{k-1}=m\ge3(k+1)$, $\frac m2\le a_k=c\le m$ and $|T|\le\lceil m/2\rceil^{k-1}\lceil c/2\rceil$, some such Pauli on the last block fixes at least $m^{k-2}/2^{k+2}$ terms.

## Description

Proof of (a): the last pair is well defined; a grid point $(y_1,\dots,y_k)$ is covered by $(l,\mathbf x)$ iff $x_j=y_j+\langle d_l\rangle$ for $j<k$ and $y_k+\sum_{j<k}y_j\in\{s_l,s_l+d_l\}$, which holds for exactly one $l$; multiplicities: the other $k-2$ cosets are free, resp. the sum of $k-1$ cosets is prescribed. Drops: restricted to $x_i=x_j=0$, $Qt=0$ for every term (a weight-one block string plus a vector with ones at $i,j$ has a one at $i$ or $j$), so the restricted projected terms are $\frac12\langle00|_{ij}t$, nonzero except for the terms with pair $\{i,j\}$ in that block, and of disjoint supports. (b): a term covers $\le2^k$ grid points, $\le2^{k-1}$ if its $\beta$-factor is a basis state, and each grid point is covered, so at least $\prod a_b/2^{k-1}-|T|$ terms have a phased pair in $\beta$; each is fixed by exactly one of the $\le2a_\beta^2$ operators $\pm X_zX_{z'}$, $\pm X_zY_{z'}$; the special case uses $(1+\frac1m)^{k-1}(1+\frac2m)\le e^{(k+1)/m}\le\frac32$ and $c\le m$. $k=2,3$ of (a) are [[S37940]](a)-(c); (b) generalises [[S37940]](d).

Meaning for layer induction. If products are optimal, universal sharing laws at layer $k$ are capped at drop $(m/2)^{k-2}$ (relative exponent $\frac{k-2}{k-1}$): at $k=3$ this is the barrier of [[S37946]], but at $k\ge4$ it is $\ge m^2/4$, so the spread decompositions do not block the universal forms of [[S38012]] (ESM at layer $k$) or of [[S38011]] with $\alpha\le\frac{k-2}{k-1}$. By (b), optimal decompositions of product type satisfy universal ESM at layer 4 with every $\epsilon<1$ (kill $\ge m^2/64$ by one R5 move), whereas at layer 3 (b) gives only $m/32$. A counterexample to universal sharing at layer $\ge4$ must be entangled across blocks.

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.4.

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/16-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
