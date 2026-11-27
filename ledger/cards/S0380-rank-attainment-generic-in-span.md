---
id: S0380
aliases: [S0380]
kind: theorem
title: rank-attainment is generic in a fixed stabilizer span (integral perturbation keeps all negative valuations)
status: refereed
priority: archived
date: 2026-10-05
round: attacks/round26-towers
uses: [S0001, S0041, S0100, S0101, S0141]
related: [S0171, S0172, S0147, S0165, S0169, S0159, S0208, S0143]
proofs: [attacks/round26-towers/02-tall-towers.md]
referees: [attacks/round27-genericity/01-referee-A.md, attacks/round27-genericity/02-referee-B.md, attacks/round36-referee/referee-N67.md]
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

Refereed 2026-10-06 by two independent referees (round 27, `attacks/round27-genericity/01-referee-A.md`, `02-referee-B.md`): **Correct**, full re-derivations of Lemma 1.1 and items (1) to (4). Notes recorded there, no statement change: in the basis variant "integral" means $R$-integral unless the basis lies in $\mathbb Z[i]^{2^n}$ (stabilizer bases do); the independence of the terms of a rank-attaining decomposition in (2) is immediate and does not need [[S0141]], which is used only for "hereditarily rigid" in (1); the perturbation preserves only the negative valuations (depth, deep web, classes $J_j$ for $j<e$), not shallow coefficients or carries; for full valuation profiles below $2m$ the same proof works with the grid $2^m\{0,\dots,K\}^M$.

## History

- 2026-10-05 created in round 26 by agent 02.
- 2026-10-06 refereed Correct by referees A and B of round 27; status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N67.md`): Minor. Lemma 1.1 and (1)-(4) re-derived. Slip: (4) applies S0101 to non-integral $t_0$, but S0101 is sealed for $t\in L_V$; the route 01 proof extends verbatim to all $t\in V$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
