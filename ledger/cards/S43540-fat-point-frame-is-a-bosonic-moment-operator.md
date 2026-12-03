---
id: S43540
aliases: [S43540]
kind: proposition
title: the fat-point frame is a bosonic moment operator - Sigma_(k,d) <= sum_s binom(n_s,d+1) = binom(k,d+1) P_k (Q_(d+1) x I) P_k <= binom(k,d+1) Sigma_(k,d), so mu <= lambda_(k,d) <= binom(k,d+1) mu
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42205-bosonic-frame
uses: [S0001, S42200]
assumes: []
concludes: []
related: [S42205, S42134, S42206, S42202]
proofs: [attacks/auto-S42205-bosonic-frame/README.md#01-bosonic-sandwich]
referees: [attacks/auto-S42205-bosonic-frame/referees.md#01-referee-s43540]
superseded_by:
tags: [polynomial-method, fat-points, spectral, NORM-BASED]
lean:
statement_sha: 2f643ead8f008d3a
---

## Statement

Let $n\ge1$, $N=2^n$, $S_n$ the $n$-qubit stabilizer states (one per ray), $k>d\ge1$ and $t=d+1$. On $\mathrm{Sym}^k(\mathbb C^N)\subseteq(\mathbb C^N)^{\otimes k}$, with $P_k$ the symmetrizer, let $\Sigma_{k,d}=\sum_{s\in S_n}\Pi_s$, $\Pi_s$ the orthogonal projector onto $s^{t}\cdot\mathrm{Sym}^{k-t}$, and $J_{k,d}$ its range ([[S42200]]). For a unit vector $e$ let $n_e=\sum_{i=1}^k(|e\rangle\langle e|)_i$ on $\mathrm{Sym}^k$, and let $Q_t=\sum_{s\in S_n}(|s\rangle\langle s|)^{\otimes t}$. Then:

1. $\Pi_s=\mathbf 1[n_s\ge t]$ (spectral projector of $n_s$), and $\binom{n_s}t=\binom kt P_k\big((|s\rangle\langle s|)^{\otimes t}\otimes I^{\otimes(k-t)}\big)P_k$ on $\mathrm{Sym}^k$.
2. With $M_{k,t}=\sum_s\binom{n_s}t=\binom ktP_k(Q_t\otimes I^{\otimes(k-t)})P_k$: $\Sigma_{k,d}\le M_{k,t}\le\binom kt\Sigma_{k,d}$, and both have kernel $J_{k,d}^\perp\cap\mathrm{Sym}^k$.
3. With $\lambda_{k,d}$ the least nonzero eigenvalue of $\Sigma_{k,d}$ and $\mu_{k,t}$ that of $P_k(Q_t\otimes I^{\otimes(k-t)})P_k$ on $\mathrm{Sym}^k$: $\mu_{k,t}\le\lambda_{k,d}\le\binom kt\mu_{k,t}$.

## Description

What it says. Each projector of the fat-point frame of [[S42205]] counts whether at least $d+1$ of the $k$ bosons sit in the mode $s$. Replacing the indicator by the normal-ordered moment $\binom{n_s}{d+1}=\frac1{(d+1)!}(a_s^\dagger)^{d+1}a_s^{d+1}$ changes the frame by at most the factor $\binom k{d+1}$, and the moment sum is a compression of the (unnormalised) stabilizer moment operator $Q_{d+1}$.

Proof. Occupation-number basis in an orthonormal basis starting with $s$ (Lemma 1.1); $\binom{n_s}t$ is the symmetrized $t$-body operator (Lemma 1.2); the scalar inequality $\mathbf 1[m\ge t]\le\binom mt\le\binom kt\mathbf 1[m\ge t]$ on $\{0,\dots,k\}$ and functional calculus. NORM-BASED.

Use. At the DD' parameters $\binom k{d+1}=2^{O(d\log n)}=2^{o(nd)}$, so DD' is a statement about $P_k(Q_{d+1}\otimes I)P_k$; with [[S43541]] it becomes the symmetrization constant of [[S43542]].

## Evidence

`attacks/auto-S42205-bosonic-frame/README.md#01-bosonic-sandwich`; numerical check of item 2 and 3 at $n=1,2$ in `#04-numerics` (`bosonic_check.py`).

## History

- 2026-12-02 created by agent E (claim PR 115).
- 2026-12-02 refereed Correct with minor remarks by a fresh referee (`01-referee-S43540.md`, with a hand check at $n=1$, $k=3$, $t=2$): the final division by $\binom kt$, why $X=P_kXP_k$, and the two readings of $Q_t$ are now written out in the proof.
