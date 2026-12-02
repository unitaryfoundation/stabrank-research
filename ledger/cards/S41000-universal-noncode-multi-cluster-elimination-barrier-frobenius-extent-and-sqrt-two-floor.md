---
id: S41000
aliases: [S41000]
kind: theorem
title: Universal non-code multi-cluster elimination barrier - Frobenius-extent law and sqrt(2) per-cluster floor for arbitrary bounded-extent A and stabilizer-preserving or rank-bounded M_alpha (corrected replacement for S40881)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2301, S39690, S40761, S40880]
assumes: []
concludes: []
related: [S39481, S39565, S39692, S40644, S40760, S40881, S40883]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md, attacks/round62-dicke-beyond-32-25/16-referee-13.md]
referees: []
superseded_by: S42128
tags: [barrier, block-elimination, multi-cluster, non-code, Clifford, extent, NORM-BASED, round62]
lean:
statement_sha: a0791955e9a5ab16
---

## Statement

(a) *(Frobenius--extent law.)* For every $n\ge1$ and every linear operator $A$ on $(\mathbb C^2)^{\otimes n}$ with $D_{\mathrm{abs}}:=\sup_{\|v\|=1}\Lambda_S(Av)^2<\infty$,
$$\|A\|_F^2\ \le\ (n^2+4n)\,D_{\mathrm{abs}}.$$

(b) *(Universal non-code / arbitrary-$A$ multi-cluster elimination floor.)* Let $W\subsetneq(\mathbb C^2)^{\otimes n}$ be a proper subspace and let $d_*\in[0,n]$ be such that every stabilizer code $\mathcal K\perp W$ has codimension at least $d_*$ (in particular $W=\mathrm{span}(I)$ for any $m\le2d_{\max}+1$ phases $I\subseteq\Phi$ from [[S40761]](a), where $d_*=\lceil m/2\rceil\le n$). Suppose $I-A=\sum_\alpha\lambda_\alpha M_\alpha$ (finite sum) where $A$ is any linear operator on $(\mathbb C^2)^{\otimes n}$ satisfying $\delta:=\|A\|_F/2^{n/2}<1$ (in particular $\delta\le\sqrt{(n^2+4n)D_{\mathrm{abs}}/2^n}$ by (a)).

1. If every $M_\alpha$ is stabilizer-preserving ($M_\alpha(\mathrm{Stab}_n)\subseteq\mathbb C\cdot\mathrm{Stab}_n$) with $M_\alpha|_W=0$, then
   $$\max_{s\in\mathrm{Stab}_n}\Big(\sum_\alpha|\lambda_\alpha|\,\|M_\alpha|s\rangle\|\Big)^2\ \ge\ \frac{(1-\delta)^2}{1+2^{d_*-n}}\,2^{d_*}.$$
   If in addition $\ker(I-A)\subseteq\bigcap_\alpha\ker M_\alpha$, then some $s_0\in\mathrm{Stab}_n$ with $(I-A)s_0\ne0$ satisfies $\bigl(\sum_\alpha|\lambda_\alpha|\|M_\alpha s_0\|\bigr)^2\ge\frac{(1-\delta)^2}{(1+\delta)^2(1+2^{d_*-n})}2^{d_*}\|(I-A)s_0\|^2$.
2. More generally, if every $M_\alpha$ is an arbitrary linear operator of rank at most $R:=2^{n-d_*}$ (without any stabilizer-preserving or partial-isometry hypothesis), then
   $$\max_{s\in\mathrm{Stab}_n}\Big(\sum_\alpha|\lambda_\alpha|\,\|M_\alpha|s\rangle\|\Big)^2\ \ge\ \frac{(1-\delta)^2}{2}(1+2^{-n})\,2^{d_*}.$$

(c) *(Pairwise general-position $m=4$ obstruction.)* If $W=\mathrm{span}(|\phi_1\rangle,\dots,|\phi_m\rangle)$ with $|\phi_1\rangle,\dots,|\phi_m\rangle\in\mathrm{Stab}_n$ in pairwise general position ($\overline{H_i}\cap\overline{H_j}=\{0\}$ for all $i\ne j$), then every stabilizer code $\mathcal K\perp W$ has codimension $d\ge\lceil\log_2(m+1)\rceil$. In particular, for $n\ge3$ and $m=4$, $d_*=3\le n$ forces cost at least $(1-o(1))8$ ($2^{3/4}$ per state) in (b)(1) on pairwise-GP $4$-tuples, while generic $4$-tuples from [[S40761]](a) have $d_*=2\le n$ and floor cost at $(1-o(1))4$ (so cost $<4$ is impossible).

## Description

NORM-BASED. Corrected replacement for [[S40881]] (see `attacks/round62-dicke-beyond-32-25/16-referee-13.md`). Adds the missing hypothesis $d_*\in[0,n]$ in Clause (b) (and $n\ge3$ for the $m=4$ application in Clause (c)). Without $d_*\le n$, the condition on stabilizer codes $\mathcal K\perp W$ can hold vacuously for arbitrary $d_*>n$ (e.g. $W=\mathbb C|\psi\rangle$ where $|\psi\rangle$ has nonzero overlap with every stabilizer state and $F_S(|\psi\rangle)\le(n^2+4n)/2^n$), breaking the proof step $R_\alpha=1\le 2^{n-d_*}$ for rank-$1$ stabilizer-preserving operators and yielding an explicit counterexample to [[S40881]](b)(1) at $n=15$, $d_*=n+10$ via $I-P_W=\frac{2^n}{|\mathrm{Stab}_n|}\sum_{\sigma\in\mathrm{Stab}_n}|\sigma\rangle\langle\sigma|(I-P_W)$ (LHS $<0.787\cdot2^{15}$ vs RHS $>0.988\cdot2^{15}$). With $d_*\in[0,n]$, $R=2^{n-d_*}\ge1$ covers rank-$1$ operators and every step of the proof holds without loss.

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.2 (Theorem 2).
- `attacks/round62-dicke-beyond-32-25/16-referee-13.md`, Section 2 (`S40881` counterexample and replacement verification).
- Counterexample to the last sentence of (c) (`attacks/auto-S40761-referee-multi-cluster-barrier/03-referee-S41000.md`, Section 4; rechecked in `attacks/auto-S40761-referee-multi-cluster-barrier/04-successor-S42128.md`): $W$ spanned by four phases of [[S40761]](a) ($d_*=2$), $A=I-2^{-n}(I-P_W)$ (so $\delta<1$), $M_\sigma=|\sigma\rangle\langle\sigma|(I-P_W)$, $\lambda_\sigma=1/|\mathrm{Stab}_n|$. All hypotheses of (b)(1) hold and the cost is at most $1<4$.

## History

- 2026-11-25 created in round 62 by referee 16 as the corrected replacement for S40881.
- 2026-12-02 fresh referee (agent C, PR 23): Wrong, on the last sentence of (c) only (`attacks/auto-S40761-referee-multi-cluster-barrier/03-referee-S41000.md`). (a), (b)(1), (b)(2) and the first sentence of (c) were confirmed step by step. The $(1-o(1))$ factors need $\delta\to0$, which is not assumed, and "cost $<4$ is impossible" fails (counterexample in Evidence). The statement, not the proof, is at fault: deprecated, superseded by S42128, which keeps the true clauses and states the floors $8(1-\delta)^2/(1+2^{3-n})$ and $4(1-\delta)^2/(1+2^{2-n})$.
