---
id: S40684
aliases: [S40684]
kind: theorem
title: multi-block linear absorption breaks m^2 up to (Jm)^2 / log(Jm) and uniform Dicke linear absorption up to n^2 / log n for all 1 <= k <= n - 1 (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0300, S0314, S3796, S40484, S40486, S40489, S40683]
assumes: []
concludes: []
related: [S38018, S38297, S39262, S39268, S39784, S40485]
proofs: [attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md]
referees: [attacks/round62-dicke-beyond-32-25/11-referee-08.md]
superseded_by:
tags: [W-tower, Dicke, general-k, spanning-number, linear-absorption, lower-bound, NORM-BASED, round62]
lean:
statement_sha: dcd334bc5687c3cd
---

## Statement

Fix $\delta\in(0,\frac12)$, $J\ge 1$, $m\ge 4$, a finite qubit set $R$, and a nonzero subspace $Q\subseteq\mathbb C^{\mathbb F_2^R}$ of dimension $D=\dim Q\ge 1$. Put
$$B^{(1)}_{J,m}(\delta):=J(m-2)-\left\lceil m\ln\frac{1-\delta}{1-2\delta}\right\rceil-\log_2(Jm),\qquad B_{J,m}(\delta):=J(m-2)-\left\lceil m\ln\frac{1-\delta}{1-2\delta}\right\rceil-2\log_2(Jm).$$
- (a) (Elementary, non-NORM-BASED.) Whenever $B^{(1)}_{J,m}(\delta)\ge 1$, $\mathcal S(W_m^{\otimes J}\otimes Q)\ge D+\min\big\{\lceil\delta D\rceil,\,\lceil B^{(1)}_{J,m}(\delta)/2\rceil\big\}$.
- (b) (NORM-BASED.) Whenever $B_{J,m}(\delta)\ge 1$,
  $$\mathcal S\big(W_m^{\otimes J}\otimes Q\big)\ \ge\ D+\min\left\{\lceil\delta D\rceil,\ \left\lceil\frac{B_{J,m}(\delta)^2}{32\log_2(2Jm)}\right\rceil-1\right\}.$$
  In particular, for every $\delta\in(0,\frac12)$ there exist $c(\delta)>0$ and $m_0(\delta)$ such that for all $J\ge\max\big(2,\lceil 2\ln\frac{1-\delta}{1-2\delta}\rceil\big)$, all $m\ge m_0(\delta)$, and every subspace $Q$ with $1\le\dim Q\le c(\delta)\frac{(Jm)^2}{\log_2(2Jm)}$, $\mathcal S(W_m^{\otimes J}\otimes Q)\ge(1+\delta)\dim Q$. At $J=\lceil m^\theta\rceil$ ($\theta>0$), this crosses $m^2$ up to $c(\delta)m^{2+2\theta}/\log_2(2m^{1+\theta})$.
- (c) (NORM-BASED; layer-uniform Dicke linear absorption.) For every $\delta\in(0,\frac12)$, there exist $c'(\delta)>0$ and $n_0(\delta)$ **independent of $k$** such that for all $n\ge n_0(\delta)$, every integer $1\le k\le n-1$ (including $D^n_{\lfloor n/2\rfloor}$), and every nonzero subspace $Q$ (on any number of qubits) with $\dim Q\le c'(\delta)\frac{n^2}{\log_2(2n)}$, $\mathcal S(D^n_k\otimes Q)\ge(1+\delta)\dim Q$.

## Description

Combines multi-block fat-kernel extraction ([[S40683]]) with [[S40484]](a),(b) to break the $m^2/\log m$ single-block threshold of [[S40486]] by a factor of $J^2$, crossing $m^2$ up to $m^{2+2\theta}/\log m$ at height $J=\lceil m^\theta\rceil$ (right up to the Height Lemma boundary of [[S38018]]/[[S38297]]). For Dicke states $D^n_k\otimes Q$, combining [[S40486]] ($k=1$), [[S40489]] ($2\le k<J_0(\delta)$), and part (b) via [[S0314]] + [[S3796]] ($J_0(\delta)\le k\le n/2$, plus $X^{\otimes n}$ symmetry) eliminates the rapid $k$-degradation of [[S40489]] and certifies $(1+\delta)\dim Q$ up to $c'(\delta)n^2/\log_2(2n)$ uniformly across every layer $1\le k\le n-1$. Clauses (b) and (c) are NORM-BASED via [[S40484]](b).

## Evidence

- `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md`, Section 1.2 (Theorem 1.5).

## History

- 2026-11-25 created in round 62 by line 08 (wave 2).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
