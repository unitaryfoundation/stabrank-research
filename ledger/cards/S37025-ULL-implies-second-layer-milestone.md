---
id: S37025
aliases: [S37025]
kind: theorem
title: ULL implies the second-layer milestone - if S37024 holds with constant C then gamma(m,m) and chi(D^n_2) exceed n^(1+eps) for every eps below beta/(2+3 beta), beta = 1/log2(6C+2)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S37023, S36780, S36660, S35821, S36372, S0030, S0320, S37024]
assumes: []
concludes: []
related: [S37020, S37021, S36823, S36822, S36864, S36863, S1125]
proofs: [attacks/round55-beyond-linear/17-polynomial-closure.md]
referees: [attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md, attacks/round56-milestone/06-referee-02b.md]
superseded_by:
tags: [W-state, product, Dicke, reduction, polynomial, NORM-BASED, second-layer]
lean:
statement_sha: 07c88cd0f7ee93f4
---

## Statement

Suppose the statement of S37024 holds with constants $C\ge2$, $A\ge1$. Put $\lambda=3C+1$, $\beta=1/\log_2(2\lambda)$ and $\epsilon_*=\beta/(2+3\beta)$. (a) In the setting of S37024, a term $t$ of maximal dimension with $p=\dim\pi_B(A_t)\ge24C\lambda A\Lambda(K)$ is fixed, together with at least $s$ other terms where $s+1>(p/(24C\lambda A\Lambda(K)))^\beta$, by one Hermitian Pauli whose $X$-part has at least two ones in $B$. (b) For every $0<\epsilon<\epsilon_*$ there is $m_0$ with $\chi(W_m\otimes W_m)\ge m^{1+\epsilon}$ for $m\ge m_0$, and $\chi(D^n_2)\ge n^{1+\epsilon}$ for all large $n$.

## Description

(a) S37023(b) with $\delta$ the Lagrangian distance, $\pi(u)=\dim\pi_B(A_u)$ (1-Lipschitz by S36780(b)) and $r_0=A\Lambda(K)$ gives $s$ terms with $\sum(\delta(t,u)+1)\le p/(6C)\le p-2$; the cluster Pauli of S36780(d) fixes them and $t$. (b) Descent as in S36782/S37021: at each stage the top term has block projection $\ge\pi=\frac{m^2}{16K}-\frac12$ (block reach S36372), the same $s$ works at every stage because S37023(b) depends only on $\pi$ and $r_0=A\Lambda(K)$, and the R5 move S35821 removes two coordinates and $s+1$ terms; so $K\ge\frac m4(\pi/(24C\lambda A\Lambda(K)))^\beta$. If $K<m^{1+\epsilon}$ the right side is $m^{1+\beta(1-3\epsilon)/2-o(1)}>m^{1+\epsilon}$, a contradiction. Transfer to $D^n_2$ by $\frac12(I-Z_{B_1})$ and monotonicity. With $C=7$ (the constant of the proved part of S37024): $\beta\approx0.183$, $\epsilon_*\approx0.072$. Compare S36823 (NP-B-poly implies S1125) and S36864 (LNP0 implies NP): ULL is a metric hypothesis on all zero-sum free decompositions, independent of paddings.

## Evidence

`attacks/round55-beyond-linear/17-polynomial-closure.md`, Section 1.6 (Theorem N and its proof).

## History

- 2026-11-22 created in round 55 by line 17.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); hypothesis now a theorem, moved to uses: S37024; one-sided assumes/concludes moved to related: S1125; refereed by attacks/round55-beyond-linear/20-referee-17.md, attacks/round55-beyond-linear/23-referee-17b.md, attacks/round56-milestone/06-referee-02b.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
