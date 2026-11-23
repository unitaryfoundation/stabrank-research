---
id: S36860
aliases: [S36860]
kind: proposition
title: padding summand form - a padding is a sub-sum vanishing on the top support; sub-sums of profile-minimal optimal decompositions are profile-minimal optimal; hull, overhang and symmetry moves
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0316, S36474]
assumes: []
concludes: []
related: [S36476, S36822, S36863, S36864, S36514, S36550]
proofs: [attacks/round55-beyond-linear/12-padding-adversary.md]
referees: []
superseded_by: S36991
tags: [W-state, product, padding, re-basing, normal-form, second-layer]
lean:
statement_sha: 993b55dd43b47bd5
---

## Statement

Let $T$ be an optimal decomposition of a vector $\phi$ (coefficients $c_u\ne0$) whose profile $(n_D)_D$, $n_D=\#\{u\in T:\dim A_u=D\}$ read from the largest $D$ down, is lexicographically minimal among optimal decompositions. For $S\subseteq T$ put $h_S=\sum_{u\in S}c_uu$. (a) $P\subseteq T\setminus\{t\}$ satisfies $c_tt+\sum_{u\in P}c_uu\equiv0$ on $A_t$ iff $h_{\{t\}\cup P}$ vanishes on $A_t$. (b) For every $S\subseteq T$, $S$ is an optimal and profile-minimal decomposition of $h_S$. (c) Every $u\in T$ has $A_u\subseteq\mathrm{aff}(\mathrm{supp}\,\phi)$; hence if $t$ has maximal dimension in $T$ and $P$ pads $t$ as in (a), then $A_t\subseteq\mathrm{aff}(\mathrm{supp}\,h_S)$, $S=\{t\}\cup P$, and $A_t$ has codimension $\ge2$ there. (d) In the situation of (c), with $e_u=\dim(V_t+V_u)-\dim A_t$, $J_0=\{u\in P:e_u=0\}$ and $J_2=\{u\in P:e_u\ge2\}$: $|J_2|\ge|J_0|+2$. (e) Every Hermitian Pauli $Q\ne\pm I$ with $Qh_S=h_S$ satisfies $Qu=u$ for all $u\in S$.

## Description

(b) is the key: a move on a padding that reads only the padded sub-sum is a re-decomposition of $h_S$, so the paddings that survive every such move are exactly the profile-minimal optimal decompositions of some vector with a top term inside the zero set of that vector (the local paddings of S36862, S36863). Proofs: (b) substitute a smaller or lex-smaller decomposition of $h_S$ into $T$; (c) multiply every term by the indicator of the hull, which does not raise dimensions and fixes $\phi$; a hyperplane $A_t$ of the hull would leave the complementary coset as a smaller flat containing $\mathrm{supp}\,h_S$; (d) the overhang $h_S=\sum_Pc_uu\mathbf 1_{A_u\setminus F_u}$ is a sum of one state for each $u$ with $e_u=1$ and two ($u$ and $-u\mathbf 1_{F_u}$) for each $u\in J_2$; optimality gives $|J_2|\ge|J_0|+1$ and equality would drop $n_{\dim A_t}$; (e) [[S0316]] plus the fact that a wrong-sign term is removed by $\frac12(I+Q)$. Strengthens [[S36474]] ($r\ge3$, $\sum e\ge r+2$).

## Evidence

`attacks/round55-beyond-linear/12-padding-adversary.md`, Section 1.1 (Proposition 1).

## History

- 2026-11-22 created in round 55 by line 12.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); deprecated in favour of S36991 (referee).
