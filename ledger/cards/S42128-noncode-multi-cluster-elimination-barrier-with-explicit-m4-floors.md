---
id: S42128
aliases: [S42128]
kind: theorem
title: Universal non-code multi-cluster elimination barrier with explicit m = 4 floors - Frobenius-extent law, 2^(d_*) floor for stabilizer-preserving or rank-bounded M_alpha, and cost >= 8(1-delta)^2/(1+2^(3-n)) resp. 4(1-delta)^2/(1+2^(2-n)) (corrects S41000)
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S40761-referee-multi-cluster-barrier
uses: [S0001, S2301, S39690, S40761, S40880]
assumes: []
concludes: []
related: [S41000, S40881, S39565, S40760, S41402]
proofs: [attacks/auto-S40761-referee-multi-cluster-barrier/04-successor-S42128.md, attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md, attacks/round62-dicke-beyond-32-25/16-referee-13.md]
referees: [attacks/auto-S40761-referee-multi-cluster-barrier/05-referee-S42128.md]
superseded_by:
tags: [barrier, block-elimination, multi-cluster, non-code, Clifford, extent, NORM-BASED]
lean:
statement_sha: 98487e431a4f520c
---

## Statement

(a) *(Frobenius--extent law.)* For every $n\ge1$ and every linear operator $A$ on $(\mathbb C^2)^{\otimes n}$ with $D_{\mathrm{abs}}:=\sup_{\|v\|=1}\Lambda_S(Av)^2<\infty$,
$$\|A\|_F^2\ \le\ (n^2+4n)\,D_{\mathrm{abs}}.$$

(b) *(Universal non-code / arbitrary-$A$ multi-cluster elimination floor.)* Let $W\subsetneq(\mathbb C^2)^{\otimes n}$ be a proper subspace and let $d_*\in[0,n]$ be such that every stabilizer code $\mathcal K\perp W$ has codimension at least $d_*$. Suppose $\mathbb 1-A=\sum_\alpha\lambda_\alpha M_\alpha$ (finite sum, $\mathbb 1$ the identity operator) where $A$ is any linear operator on $(\mathbb C^2)^{\otimes n}$ satisfying $\delta:=\|A\|_F/2^{n/2}<1$.

1. If every $M_\alpha$ is stabilizer-preserving ($M_\alpha(\mathrm{Stab}_n)\subseteq\mathbb C\cdot\mathrm{Stab}_n$) with $M_\alpha|_W=0$, then
   $$\max_{s\in\mathrm{Stab}_n}\Big(\sum_\alpha|\lambda_\alpha|\,\|M_\alpha|s\rangle\|\Big)^2\ \ge\ \frac{(1-\delta)^2}{1+2^{d_*-n}}\,2^{d_*}.$$
   If in addition $\ker(\mathbb 1-A)\subseteq\bigcap_\alpha\ker M_\alpha$, then some $s_0\in\mathrm{Stab}_n$ with $(\mathbb 1-A)s_0\ne0$ satisfies $\bigl(\sum_\alpha|\lambda_\alpha|\|M_\alpha s_0\|\bigr)^2\ge\frac{(1-\delta)^2}{(1+\delta)^2(1+2^{d_*-n})}2^{d_*}\|(\mathbb 1-A)s_0\|^2$.
2. If every $M_\alpha$ is an arbitrary linear operator of rank at most $R:=2^{n-d_*}$, then
   $$\max_{s\in\mathrm{Stab}_n}\Big(\sum_\alpha|\lambda_\alpha|\,\|M_\alpha|s\rangle\|\Big)^2\ \ge\ \frac{(1-\delta)^2}{2}(1+2^{-n})\,2^{d_*}.$$

(c) *($m=4$ floors.)* If $W=\mathrm{span}(|\phi_1\rangle,\dots,|\phi_m\rangle)$ with $|\phi_1\rangle,\dots,|\phi_m\rangle\in\mathrm{Stab}_n$ in pairwise general position ($\overline{H_i}\cap\overline{H_j}=\{0\}$ for all $i\ne j$), then every stabilizer code $\mathcal K\perp W$ has codimension at least $\lceil\log_2(m+1)\rceil$. Consequently, in the setting of (b)(1), writing cost $:=\max_{s\in\mathrm{Stab}_n}(\sum_\alpha|\lambda_\alpha|\|M_\alpha|s\rangle\|)^2$:
1. if $n\ge3$ and $W$ is spanned by $4$ stabilizer states in pairwise general position, then cost $\ge\frac{(1-\delta)^2}{1+2^{3-n}}\cdot8$;
2. if $W$ is spanned by $4$ phases of a set $\Phi$ from [[S40761]](a) with $d_{\max}\ge2$, then cost $\ge\frac{(1-\delta)^2}{1+2^{2-n}}\cdot4$.

## Description

NORM-BASED. Corrected replacement for [[S41000]]. Clauses (a), (b) and the first sentence of (c) are those of [[S41000]], whose referee confirmed every step. [[S41000]]'s last sentence, that cost is at least $(1-o(1))8$ resp. $(1-o(1))4$ "so cost $<4$ is impossible", is false as stated: the floors carry the factor $(1-\delta)^2$, and $\delta<1$ is all that is assumed. Its counterexample is in `attacks/auto-S40761-referee-multi-cluster-barrier/04-successor-S42128.md`: the floors (c)1 and (c)2 are the correct form. They give $(1-o(1))8$ and $(1-o(1))4$ only along families with $\delta\to0$, for instance $A$ of bounded extent $D_{\mathrm{abs}}$, where (a) gives $\delta^2\le(n^2+4n)D_{\mathrm{abs}}/2^n$. The identity operator is written $\mathbb 1$ to avoid the clash with a set of phases $I$ in [[S41000]].

## Evidence

`attacks/auto-S40761-referee-multi-cluster-barrier/04-successor-S42128.md` (the counterexample to [[S41000]]'s last sentence and the proof of (c)); `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.2 (Theorem 2); `attacks/round62-dicke-beyond-32-25/16-referee-13.md`, Section 2.

## History

- 2026-12-02 created by agent C (PR 23) as the corrected replacement for S41000, after the referee `attacks/auto-S40761-referee-multi-cluster-barrier/03-referee-S41000.md` found its last sentence false.
- 2026-12-02 refereed: fresh referee, Correct (`attacks/auto-S40761-referee-multi-cluster-barrier/05-referee-S42128.md`). Remarks: $H_i$ in (c) is the stabilizer group of $|\phi_i\rangle$; (c)1 is not vacuous (four pairwise transversal Lagrangians exist at $n=3$); in (c)2 the hypothesis of [[S40761]](a) forces $n\ge20$ (the proof file's "$\ge4$" is a weaker true bound); in the counterexample to [[S41000]], $1-\delta=\Theta(2^{-n})$, so the floors of S42128 are tiny there, consistently.
