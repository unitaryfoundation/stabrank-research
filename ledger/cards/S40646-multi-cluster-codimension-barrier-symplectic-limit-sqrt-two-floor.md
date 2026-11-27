---
id: S40646
aliases: [S40646]
kind: theorem
title: Multi-cluster codimension barrier - symplectic limit m <= 2d on generic phase lists and sharp 2^(ceil(m/2)) >= (sqrt 2)^m elimination floor
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S39481, S39483, S39690, S39692]
assumes: []
concludes: []
related: [S4455, S39404, S39565, S39784, S40645]
proofs: [attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md]
referees: []
superseded_by: S40761
tags: [barrier, block-elimination, multi-cluster, symplectic, sinha-lovitz, NORM-BASED, round62]
lean:
statement_sha: 15205d35cf31754b
---

## Statement

(a) Let $n\ge4$, $s\ge2$, and $d_{\max}\ge1$ be integers with $n>(2d_{\max}+1)(\log_2 s+d_{\max})+4$. Then there exists a list $\Phi$ of $s$ full-support $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ such that for every integer $1\le d\le d_{\max}$, no stabilizer code $\mathcal K$ on $n$ qubits of codimension $d$ ($\dim\mathcal K=2^{n-d}$) is orthogonal to more than $2d$ phases of $\Phi$. In particular, for any $m\le2d_{\max}+1$ phases of $\Phi$, every stabilizer code $\mathcal K$ orthogonal to all $m$ of them has codimension at least $\lceil m/2\rceil$.

(b) Let $W\subseteq(\mathbb C^2)^{\otimes n}$ be any subspace such that every stabilizer code $\mathcal K\perp W$ has codimension at least $d_*$ (in particular $W=\mathrm{span}(I)$ for any $m\le2d_{\max}+1$ phases $I\subseteq\Phi$ from (a), with $d_*\ge\lceil m/2\rceil$).
1. If $(I-P_W)\delta_0=\sum_\alpha\lambda_\alpha M_\alpha\delta_0$ with $M_\alpha=W_\alpha\Pi_{\mathcal K_\alpha}$ where $\mathcal K_\alpha\perp W$ is a stabilizer code and $W_\alpha$ is a Clifford isometry on $\mathcal K_\alpha$ (so $\mathcal C'_\alpha=W_\alpha(\mathcal K_\alpha)$ is a stabilizer code with $Z$-subgroup of size $2^{t_\alpha}$), then
   $$\Big(\sum_\alpha|\lambda_\alpha|\,2^{t_\alpha/2}\|M_\alpha\delta_0\|\Big)^2\ \ge\ 2^{d_*}\big(1-\|P_W\delta_0\|^2\big)\|(I-P_W)\delta_0\|^2.$$
2. If $I-P_W=\sum_\alpha\lambda_\alpha W_\alpha\Pi_{\mathcal K_\alpha}$ with $\mathcal K_\alpha\perp W$ stabilizer codes and $W_\alpha$ isometric on $\mathcal K_\alpha$, then some normalized stabilizer state $s_0$ with $(I-P_W)s_0\ne0$ satisfies
   $$\Big(\sum_\alpha|\lambda_\alpha|\,\|W_\alpha\Pi_{\mathcal K_\alpha}(I-P_W)s_0\|\Big)^2\ \ge\ 2^{d_*}\,\frac{1-(\dim W)/2^n}{1+2^{d_*-n}}\,\|(I-P_W)s_0\|^2.$$

## Description

NORM-BASED (for (b); (a) is elementary). Extends the single-cluster barriers [[S39481]], [[S39690]], [[S39692]] (and Line 03's Z-type extension) to simultaneous multi-cluster elimination of $m$ phases or codes. While [[S40645]] proves that multi-cluster elimination genuinely beats factor $2$ per cluster (achieving $4^{1/3}=2^{2/3}\approx1.587$ at $m=3$), this theorem establishes the exact symplectic floor $2^{\lceil m/2\rceil}\ge(\sqrt2)^m$ — sharp at $m=1,2,3$ via [[S2301]] and [[S40645]] — showing that code-valued multi-cluster elimination cannot beat factor $\sqrt2$ per cluster and therefore remains capped at exponent $\gamma=\frac12$ for [[S39404]], [[S39565]], and [[S39784]].

Proof idea: (a) a fixed codimension-$d$ stabilizer code $\mathcal K$ is orthogonal to a uniform $\mathbb Z_4$-quadratic phase $\phi$ iff some $g\in G_{\mathcal K}\setminus\{I\}$ has $g\phi=-\phi$, which for $a_g\ne0$ holds with probability $\le2^{-(n+1)}$ (uniform $Ba$ and independent uniform linear sign bit); union-bounding over $<2^{2dn+2}$ codimension-$d$ codes and $\binom s{2d+1}$ tuples gives total failure probability $<1/12$. (b)(1) applies [[S39483]](a) to $\mathcal C'_\alpha$ (where $|U'_\alpha|=|G'_\alpha|/2^{t_\alpha}\ge2^{d_*-t_\alpha}$) and Cauchy-Schwarz at $\delta_0$; (b)(2) applies the 2-design proof of [[S39690]] with $R=2^{n-d_*}$.

## Evidence

`attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md`, Section 1.6 (Theorem 7).

## History

- 2026-11-25 created in round 62 by line 07.
