---
id: S40881
aliases: [S40881]
kind: theorem
title: Universal non-code multi-cluster elimination barrier - Frobenius-extent law and sqrt(2) per-cluster floor for arbitrary bounded-extent A and stabilizer-preserving or rank-bounded M_alpha
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2301, S39690, S40761, S40880]
assumes: []
concludes: []
related: [S39481, S39565, S39692, S40644, S40760, S40883]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md]
referees: []
superseded_by: S41000
tags: [barrier, block-elimination, multi-cluster, non-code, Clifford, extent, NORM-BASED, round62]
lean:
statement_sha: 7bee8d3365ae716a
---

## Statement

(a) *(Frobenius--extent law.)* For every $n\ge1$ and every linear operator $A$ on $(\mathbb C^2)^{\otimes n}$ with $D_{\mathrm{abs}}:=\sup_{\|v\|=1}\Lambda_S(Av)^2<\infty$,
$$\|A\|_F^2\ \le\ (n^2+4n)\,D_{\mathrm{abs}}.$$

(b) *(Universal non-code / arbitrary-$A$ multi-cluster elimination floor.)* Let $W\subsetneq(\mathbb C^2)^{\otimes n}$ be a proper subspace such that every stabilizer code $\mathcal K\perp W$ has codimension at least $d_*$ (in particular $W=\mathrm{span}(I)$ for any $m\le2d_{\max}+1$ phases $I\subseteq\Phi$ from [[S40761]](a), where $d_*\ge\lceil m/2\rceil$). Suppose $I-A=\sum_\alpha\lambda_\alpha M_\alpha$ (finite sum) where $A$ is any linear operator on $(\mathbb C^2)^{\otimes n}$ satisfying $\delta:=\|A\|_F/2^{n/2}<1$ (in particular $\delta\le\sqrt{(n^2+4n)D_{\mathrm{abs}}/2^n}$ by (a)).

1. If every $M_\alpha$ is stabilizer-preserving ($M_\alpha(\mathrm{Stab}_n)\subseteq\mathbb C\cdot\mathrm{Stab}_n$) with $M_\alpha|_W=0$, then
   $$\max_{s\in\mathrm{Stab}_n}\Big(\sum_\alpha|\lambda_\alpha|\,\|M_\alpha|s\rangle\|\Big)^2\ \ge\ \frac{(1-\delta)^2}{1+2^{d_*-n}}\,2^{d_*}.$$
   If in addition $\ker(I-A)\subseteq\bigcap_\alpha\ker M_\alpha$, then some $s_0\in\mathrm{Stab}_n$ with $(I-A)s_0\ne0$ satisfies $\bigl(\sum_\alpha|\lambda_\alpha|\|M_\alpha s_0\|\bigr)^2\ge\frac{(1-\delta)^2}{(1+\delta)^2(1+2^{d_*-n})}2^{d_*}\|(I-A)s_0\|^2$.
2. More generally, if every $M_\alpha$ is an arbitrary linear operator of rank at most $R:=2^{n-d_*}$ (without any stabilizer-preserving or partial-isometry hypothesis), then
   $$\max_{s\in\mathrm{Stab}_n}\Big(\sum_\alpha|\lambda_\alpha|\,\|M_\alpha|s\rangle\|\Big)^2\ \ge\ \frac{(1-\delta)^2}{2}(1+2^{-n})\,2^{d_*}.$$

(c) *(Pairwise general-position $m=4$ obstruction.)* If $W=\mathrm{span}(|\phi_1\rangle,\dots,|\phi_m\rangle)$ with $|\phi_1\rangle,\dots,|\phi_m\rangle\in\mathrm{Stab}_n$ in pairwise general position ($\overline{H_i}\cap\overline{H_j}=\{0\}$ for all $i\ne j$), then every stabilizer code $\mathcal K\perp W$ has codimension $d\ge\lceil\log_2(m+1)\rceil$. In particular, at $m=4$, $d_*\ge3$ forces cost at least $(1-o(1))8$ ($2^{3/4}$ per state) on pairwise-GP $4$-tuples, while generic $4$-tuples from [[S40761]](a) have $d_*\ge2$ and floor cost at $(1-o(1))4$ (so cost $<4$ is impossible).

## Description

NORM-BASED. Completely seals the non-code / Clifford-twisted ($U\ne I$) / arbitrary-$A$ ($A\ne P_W$) loophole explicitly left outside [[S40761]](b). Because every absorbed operator $A$ usable in an extent step (including sums of [[S40644]] operators $2^{-r}U\Pi_{\mathcal M}$ and [[S40882]] non-abelian averages) obeys $\|A\|_F^2\le(n^2+4n)D_{\mathrm{abs}}\ll 2^n$, its trace is $o(2^n)$, while [[S40880]] forces every stabilizer-preserving $M_\alpha$ killing $W$ to be a scaled partial isometry of rank $\le2^{n-d_*}$. The stabilizer 2-design moments of [[S39690]] then force branching factor $\ge(1-o(1))2^{\lceil m/2\rceil}\ge(1-o(1))(\sqrt2)^m$ — tightly matched by [[S40883]]'s $2^{d/(2d-1)}\searrow\sqrt2$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.2 (Theorem 2).

## History

- 2026-11-25 created in round 62 by line 13.
