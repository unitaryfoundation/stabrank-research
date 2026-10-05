---
id: S0380
aliases: [S0380]
kind: theorem
title: rank-attainment is generic in a fixed stabilizer span (integral perturbation keeps all negative valuations)
status: proved
priority: high
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0100, S0101, S0141]
related: [S0171, S0172, S0147, S0165, S0169, S0159, S0208, S0143]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, genericity]
statement_sha: 032f3935c48dd25a
---

## Statement

Let $s_1,\dots,s_M$ be linearly independent stabilizer states in $\mathbb C^{2^n}$ with span $V$, and $t_0=\sum_lb_ls_l$ with $b\in\mathbb Q(i)^M$. Then there is $k\in\mathbb Z^M$ such that $t=t_0+\sum_lk_ls_l$ satisfies: (1) $\chi(t)=M$, so $t=\sum_l(b_l+k_l)s_l$ is rank-attaining (hence hereditarily rigid); (2) $V$ is the only span of $M$ stabilizer states containing $t$, so $e^{\min}(t)=e^{\min}(V,t)$; (3) $v(b_l+k_l)=v(b_l)$ whenever $v(b_l)<0$; (4) $t-t_0\in L_S(V)$, so $e^{\min}(V,t)=e^{\min}(V,t_0)$, and $t$ is integral if $t_0$ is. The same holds with the $s_l$ replaced by any basis of $V$ consisting of elements of $L_S(V)$, for (1), (2), (4).

## Description

For fixed $n$ there are finitely many stabilizer rays, so the vectors of $V$ of rank $<M$, or lying in a second $M$-dimensional stabilizer span, form a finite union of proper subspaces of $V$; an integral grid $t_0+\{0,\dots,K\}^M\cdot s$ is never covered (Lemma 1.1 of the route file: each proper subspace kills at most $(K+1)^{M-1}$ grid points). Integral perturbations do not change negative valuations. Consequence: hereditary rigidity / rank-attainment imposes **no** condition on the pieces and valuation profile (depth, deep web, classes $J_j$, carries' ranks) of a decomposition beyond linear independence; minimality can only exclude exact coefficient identities (as in [[S0143]], [[S0208]]). It kills the literal forms of [[S0171]], [[S0172]], [[S0147]] (perturbed deep chain, [[S0383]]) and reduces the worst-case exchange question to lattice exponents ([[S0381]]).

## Evidence

`attacks/round26-towers/02-tall-towers.md` §1, Lemma 1.1 and Theorem 1.2. Coordinator re-checked the grid lemma (2026-10-05 message).

## History

- 2026-10-05 created in round 26 by agent 02.
