---
id: S38222
aliases: [S38222]
kind: theorem
title: code-tree barrier - decompositions of psi1 x psi2 x psi3 built by iterating junk-code identities with per-block triangles and product leaves have at least (chi1 chi2 chi3)^(log2(5)/3) terms (one level at least 5/8 chi1 chi2 chi3); two blocks (chi1 chi2)^(log2(3)/2); so at least ceil(m/2)^(log2 5) for W_m^(x)3
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S38090, S38093]
assumes: []
concludes: []
related: [S0319, S38095, S38096, S38220, S37942, S0622]
proofs: [attacks/round57-layer-three/17-referee-13.md]
referees: [attacks/round58-tower-growth/04-tower-adversary.md, attacks/round58-tower-growth/06-referee-04.md]
superseded_by:
tags: [W-state, third-layer, junk, product, barrier, upper-bound]
lean:
statement_sha: c1dcfbf76f1ef11e
---

## Statement

Let $\psi_1,\psi_2,\psi_3$ be vectors on disjoint registers, $f_b=\chi(\psi_b)$. A *node* chooses vectors $U_b,V_b$ with $\psi_b=\frac12(U_b+V_b)$, $\eta_b=\frac12(U_b-V_b)$ ($b=1,2,3$) and a coset $a+\mathcal C$ of a linear code $\mathcal C\le\mathbb F_2^3$, and uses the identity of [[S38090]] in coset form, $\psi_1\otimes\psi_2\otimes\psi_3=\frac1{|\mathcal C|}\sum_{s\in a+\mathcal C}\bigotimes_bX_b^{(s_b)}-\sum_{w\in\mathcal C^\perp\setminus0}(-1)^{a\cdot w}\bigotimes_{w_b=0}\psi_b\otimes\bigotimes_{w_b=1}\eta_b$ ($X^{(0)}=U$, $X^{(1)}=V$), whose $|\mathcal C|+|\mathcal C^\perp|-1$ summands (*pieces*) are tensor products of three vectors. A *code tree* for $\psi_1\otimes\psi_2\otimes\psi_3$ is either a *leaf*, the tensor product of optimal decompositions of the three factors ($f_1f_2f_3$ terms), or a node together with a code tree for each piece; its term count $N$ is the sum over its leaves. Then:
(a) a node all of whose pieces are leaves has $N\ge\frac58f_1f_2f_3$, and $N\ge\frac34f_1f_2f_3$ unless $\mathcal C$ is the even-weight code;
(b) every code tree has $N\ge(f_1f_2f_3)^{\alpha}$ with $\alpha=\frac13\log_25$;
(c) the same definitions with two registers and $\mathcal C\le\mathbb F_2^2$ give $N\ge\frac34f_1f_2$ for one node and $N\ge(f_1f_2)^{\theta_2}$, $\theta_2=\frac12\log_23$, for every code tree.
In particular every code tree for $W_m^{\otimes3}$ has at least $\lceil m/2\rceil^{\log_25}$ terms and every code tree for $W_m\otimes W_m$ at least $\lceil m/2\rceil^{\log_23}$.

## Description

Turns the heuristic of line 13 (file 1.3 reading 4: "idealised nested triangles stay above $m^{\log_25}$") into a theorem, and the headline of [[S38093]] ("one level of junk sharing gains at most $\frac58$") into a statement about every code, coset and choice of per-block triangles. Every construction of line 13 is a code tree: the parity identity $\chi(W_3^{\otimes3})\le5$ (tight: $2^{\log_25}=5$), the $(3,3)$ identity ($3=2^{\log_23}$), [[S0319]] recursed down to products, the triangle bounds of [[S38090]](b) and [[S38093]], the $W_5$ triangle. So the only known product-beating mechanism, iterated in any way that keeps the three blocks as tensor factors, is no threat to [[S0622]]. Not covered: cell-dependent triangles whose junk is merged across cells into a non-product vector, non-product leaves, and nodes over a cut merging two blocks.

Proof idea. With $h_\theta$ = sum over the pieces of (product of factor ranks)$^\theta$, (a) is $h_1\ge\frac58\prod f_b$ and (b) follows by induction from $h_\alpha\ge(\prod f_b)^\alpha$. $h_\theta$ is homogeneous of degree $\theta$ in each block; normalise $f_b=1$; by [[S38093]](a) each block's ranks $(p,n,j)$ satisfy $p+n,p+j,n+j\ge1$; capping at $1$ gives a polytope with vertices $(\frac12,\frac12,\frac12)$, $(1,0,1)$, $(0,1,1)$, $(1,1,0)$, $(1,1,1)$; $h_\theta$ is concave in each block for $\theta\le1$, so vertex triples suffice. Swapping $U_b\leftrightarrow V_b$ reduces to $a=0$; the eight subspaces of $\mathbb F_2^3$ up to permutation are handled by subadditivity of $t^\theta$ and the two-block parity value $(p_1p_2)^\theta+(n_1n_2)^\theta+(j_1j_2)^\theta\ge\min(1,3\cdot4^{-\theta})$; the parity code needs the vertex table (20 multisets), whose minimum is $\frac58$ at $\theta=1$ (only at the balanced point) and $1$ at $\theta=\alpha$ (balanced point: $5\cdot8^{-\alpha}=1$).

## Evidence

`attacks/round57-layer-three/17-referee-13.md`, Section 1.5 (full case analysis and vertex table).

## History

- 2026-11-23 created in round 57 by the referee of line 13 (file 17).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round58-tower-growth/04-tower-adversary.md, attacks/round58-tower-growth/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
