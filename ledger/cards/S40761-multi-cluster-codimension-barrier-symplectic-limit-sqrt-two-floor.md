---
id: S40761
aliases: [S40761]
kind: theorem
title: Multi-cluster codimension barrier - symplectic limit m <= 2d on generic phase lists and sharp 2^(ceil(m/2)) >= (sqrt 2)^m elimination floor (corrected replacement for S40646)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S39481, S39483, S39690, S39692]
assumes: []
concludes: []
related: [S4455, S39404, S39565, S39784, S40646, S40760]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md, attacks/round62-dicke-beyond-32-25/10-referee-07.md]
referees: [attacks/auto-S40761-referee-multi-cluster-barrier/02-referee-S40761.md]
superseded_by:
tags: [barrier, block-elimination, multi-cluster, symplectic, sinha-lovitz, NORM-BASED, round62]
lean:
statement_sha: a39da63bd7fb7264
---

## Statement

(a) Let $n\ge4$, $s\ge2$, and $d_{\max}\ge1$ be integers with $n>(2d_{\max}+1)(\log_2 s+d_{\max})+4$. Then there exists a set $\Phi$ of $s$ pairwise non-proportional full-support $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ such that for every integer $1\le d\le d_{\max}$, no stabilizer code $\mathcal K$ on $n$ qubits of codimension $d$ ($\dim\mathcal K=2^{n-d}$) is orthogonal to more than $2d$ phases of $\Phi$. In particular, for any $m\le2d_{\max}+1$ phases of $\Phi$, every stabilizer code $\mathcal K$ orthogonal to all $m$ of them has codimension at least $\lceil m/2\rceil$.

(b) Let $W\subsetneq(\mathbb C^2)^{\otimes n}$ be any proper subspace ($\dim W<2^n$) such that every stabilizer code $\mathcal K\perp W$ has codimension at least $d_*$ (in particular $W=\mathrm{span}(I)$ for any $m\le2d_{\max}+1$ phases $I\subseteq\Phi$ from (a) with $m<2^n$, where $d_*\ge\lceil m/2\rceil$). Let $\delta_0=|0^n\rangle\in(\mathbb C^2)^{\otimes n}$ denote the unit computational basis state ($\|\delta_0\|=1$).
1. If $(I-P_W)\delta_0=\sum_\alpha\lambda_\alpha M_\alpha\delta_0$ (finite sum) with $M_\alpha=W_\alpha\Pi_{\mathcal K_\alpha}$ where $\mathcal K_\alpha\perp W$ is a stabilizer code and $W_\alpha$ is a Clifford isometry on $\mathcal K_\alpha$ (so $\mathcal C'_\alpha=W_\alpha(\mathcal K_\alpha)$ is a stabilizer code with $Z$-subgroup of size $2^{t_\alpha}$), then
   $$\Big(\sum_\alpha|\lambda_\alpha|\,2^{t_\alpha/2}\|M_\alpha\delta_0\|\Big)^2\ \ge\ 2^{d_*}\big(1-\|P_W\delta_0\|^2\big)\|(I-P_W)\delta_0\|^2.$$
2. If $I-P_W=\sum_\alpha\lambda_\alpha W_\alpha\Pi_{\mathcal K_\alpha}$ (finite sum) with $\mathcal K_\alpha\perp W$ stabilizer codes and $W_\alpha$ isometric on $\mathcal K_\alpha$, then some normalized stabilizer state $s_0$ with $(I-P_W)s_0\ne0$ satisfies
   $$\Big(\sum_\alpha|\lambda_\alpha|\,\|W_\alpha\Pi_{\mathcal K_\alpha}(I-P_W)s_0\|\Big)^2\ \ge\ 2^{d_*}\,\frac{1-(\dim W)/2^n}{1+2^{d_*-n}}\,\|(I-P_W)s_0\|^2.$$

## Description

NORM-BASED (for (b); (a) is elementary). Corrected replacement for [[S40646]] (see `attacks/round62-dicke-beyond-32-25/10-referee-07.md`). Fixes three statement-level edge cases in `S40646`:
1. In (b)(2), `S40646` allowed any subspace $W\subseteq(\mathbb C^2)^{\otimes n}$, including $W=(\mathbb C^2)^{\otimes n}$, where $I-P_W=0$ satisfies the hypothesis vacuously (empty sum) while no stabilizer state $s_0$ has $(I-P_W)s_0\ne0$. Requiring $W\subsetneq(\mathbb C^2)^{\otimes n}$ ($\dim W<2^n$) closes this edge case.
2. In (b)(1), explicitly normalizes $\delta_0=|0^n\rangle$ ($\|\delta_0\|=1$), matching `S39692` and the factor $1-\|P_W\delta_0\|^2$ (which fails for the unnormalized indicator $\mathbf 1[x=0]$ of $L^2$ norm $2^{-n/2}$).
3. In (a), guarantees the $s$ phases of $\Phi$ are pairwise non-proportional (distinct rays): since there are $2^{\binom n2+2n}\ge2^{2n}$ distinct full-support $\mathbb Z_4$-quadratic rays, the collision probability $\le\binom s22^{-2n}<s^22^{-2n}\le2^{-10}$ leaves total failure probability $<\frac1{12}+2^{-10}<1$.

## Evidence

- `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.6 (Theorem 7).
- `attacks/round62-dicke-beyond-32-25/10-referee-07.md`, Section 2 (`S40646` audit and replacement verification).

## History

- 2026-11-25 created in round 62 by referee 10 as the corrected replacement for S40646.
- 2026-12-02 refereed (agent C, PR 23): fresh referee, Correct (`attacks/auto-S40761-referee-multi-cluster-barrier/02-referee-S40761.md`). Remarks: the hypothesis $n\ge4$ is implied by the bound on $n$; in (b)1 the Clifford property of $W_\alpha$ is used only to make $\mathcal C'_\alpha$ a stabilizer code.
