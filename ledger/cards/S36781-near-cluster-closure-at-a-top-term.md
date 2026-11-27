---
id: S36781
aliases: [S36781]
kind: theorem
title: near-cluster closure - in a zero-sum free decomposition of a vector vanishing on the weight-at-least-2 set of B, a top term with block projection p >= (4s+2Lambda(K)+2)(8s+2)^s has s terms within Lagrangian distance D_s and one Pauli with two ones in B fixes s+1 terms; padded top terms included
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S36780, S36660, S35820]
assumes: []
concludes: []
related: [S36476, S36474, S36473, S36661, S36330, S36332, S36090, S36821, S36822, S36782]
proofs: [attacks/round55-beyond-linear/10-no-padding.md]
referees: [attacks/round55-beyond-linear/14-referee-10a.md, attacks/round55-beyond-linear/15-referee-10b.md]
superseded_by:
tags: [W-state, product, padding, Lagrangian, cluster, uncertainty-principle, NORM-BASED, second-layer]
lean:
statement_sha: 4e2725790c7dc4fa
---

## Statement

Let $\delta$ be as in S36780 and $\Lambda$ as in S36660. Let $B$ be a set of coordinates of $\mathbb F_2^n$ and $\phi:\mathbb F_2^n\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$. Let $T$ be a set of $K$ stabilizer states and $c_u\ne0$ ($u\in T$) with $\sum_{u\in T}c_uu=\phi$ and $\sum_{u\in N}c_uu\ne0$ for every nonempty $N\subseteq T$. Let $t\in T$ have $\dim A_t=\max_{u\in T}\dim A_u$ and put $p=\dim\pi_B(A_t)$. For an integer $s\ge1$ let $G=\lfloor\Lambda(K)\rfloor+1$, $D_0=0$, $D_{i+1}=(8s+2)D_i+4s+2G$. If $p\ge s(D_s+1)+2$, which holds whenever $p\ge(4s+2\Lambda(K)+2)(8s+2)^s$, then at least $s$ elements $u\ne t$ of $T$ satisfy $\delta(t,u)\le D_s$, and some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $t$ and $s$ other elements of $T$.

## Description

Replaces NP (S36476) in the descent: no hypothesis on paddings. Proof: if fewer than $s$ terms lie within $D_s$, some annulus $(D_i,D_{i+1}]$ around $t$ is empty; let $N$ be the ball of radius $D_i$ ($|N|\le s$) and $S=\sum_Nc_uu$. For $u\in N$: $d_u\ge d_t-D_i$, so every far term $w$ (not larger than $t$) has $2\sigma_w(u)\ge\delta(u,w)-D_i>D_{i+1}-2D_i$ (S36780(c)), while $S/u$ is invariant under a subspace $J_u$ of codimension $c\le s(2D_i+1)$; on a $J_u$-coset where $S/u$ is a nonzero constant, the face identity of $\phi$ says the far pieces cancel that constant on the weight-$\ge2$ part, with invariance $\le\dim C-G$ after restriction (S35820(a)), which S36660(a) forbids for $\le K-1$ pieces. So $S\equiv0$ on every $A_u$, $u\in N$, hence $S=0$, against zero-sum freeness. The Pauli is S36780(d). How paddings are passed: a padding cancels $t$ on $A_t$ but leaves an overhang on the partners' supports (S36474(a)), which must again be cleaned by near terms; a cluster isolated by an empty annulus that cleans all its own supports is a zero-sum. Not local (reads the whole near cluster, uses that $t$ is top for every member and minimality), so the local cap S36474(d) is not contradicted. Loss: the factor $(8s+2)^s$ from the multi-scale pigeonhole (rate $\Theta(\log p/\log\log p)$ only). At layer 1 with S33801 ($s=1$): every term of an optimal decomposition of $W_m$ has dimension $m^{1/2+o(1)}$. NORM-BASED through S36660(a) and S2303(2); falls with S36660(a), which has no independent referee yet.

## Evidence

`attacks/round55-beyond-linear/10-no-padding.md`, Section 1.2 (Theorem 2), 1.4 (tests), 2 (where the loss is).

## History

- 2026-11-22 created in round 55 by line 10.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/14-referee-10a.md, attacks/round55-beyond-linear/15-referee-10b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
