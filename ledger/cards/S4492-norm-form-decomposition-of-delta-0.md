---
id: S4492
aliases: [S4492]
kind: theorem
title: norm-form decomposition of delta_0 on 2c bits - 2^c real phases forming a group, all pairwise rank distances n, Gram matrix a regular simplex
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S4490]
assumes: []
concludes: []
related: [S2385, S4491, S4493, S4497]
proofs: [attacks/round39-fullsupport/L05-note.md]
referees: [attacks/round39-fullsupport/referee-T09.md]
superseded_by:
tags: [full-support, upper-bound, kerdock, sharpness, round39]
lean:
statement_sha: a530314abefa4ad1
---

## Statement

Let $c\ge1$, $E=\mathbb F_{2^c}\subset F=\mathbb F_{2^{2c}}$, $N(x)=x^{2^c+1}$, $\mathrm{Tr}=\mathrm{Tr}_{E/\mathbb F_2}$, and fix an $\mathbb F_2$-linear identification $F\cong\mathbb F_2^{n}$, $n=2c$. For $\lambda\in E$ put $\psi_\lambda(x)=(-1)^{\mathrm{Tr}(\lambda N(x))}$. Then:

1. each $\psi_\lambda$ is a normalised real phase, and $\psi_\lambda\psi_\mu=\psi_{\lambda+\mu}$;
2. $\delta_0=2^{-c}\sum_{\lambda\in E}\psi_\lambda$ on $\mathbb F_2^n$;
3. for $\lambda\ne\mu$ the classes of [[S4490]] satisfy $\mathrm{rk}(B_\lambda+B_\mu)=n$, and $\mathbb E\,\psi_\lambda\psi_\mu=-2^{-c}$;
4. the Gram matrix is $(1+2^{-c})I-2^{-c}\mathbf 1\mathbf 1^T$, with least eigenvalue $2^{-c}$.

## Description

A second exact decomposition at $s=2^{n/2}$, with the opposite geometry to the tower. The tower has rank distances from 2 to $n$. Here every pair is at rank distance $n$, so the class set is an $\mathbb F_2$-subspace of dimension $c$ whose nonzero elements are all nonsingular, a linear Kerdock-type set. Both have coefficient norm $\sum|c_j|=1$ and $\lambda_{\min}=1/s$.

Proof. $N(x+y)=N(x)+N(y)+\mathrm{Tr}_{F/E}(x\bar y)$ makes $\mathrm{Tr}(\lambda N)$ quadratic with polar form $\mathrm{Tr}_{F/\mathbb F_2}(\lambda x\bar y)$, nondegenerate for $\lambda\ne0$. Clause 2 is orthogonality of additive characters of $E$ with $N(x)=0$ iff $x=0$. For clause 3, $N:F^*\to E^*$ is onto, and $x\mapsto\theta x$ moves $\lambda$ to $\lambda N(\theta)$, so all $\mathbb E\psi_\nu$, $\nu\ne0$, are equal. Averaging clause 2 gives the value.

It makes three bounds exact: the dispersed threshold of [[S4493]] with equality, the group bound of [[S4497]], and $\mathrm{iso}=c$ in [[S4491]]: the lines $\theta E$ are common totally isotropic subspaces. At $c=1$ it is $\delta_{00}=\frac12(1+(-1)^{x_1+x_2+x_1x_2})$. Tensoring norm forms on blocks of size $2c_i$ interpolates to the tower, with least rank distance $2\min c_i$.

## Evidence

`attacks/round39-fullsupport/L05-note.md`, Section 4.

## History

- 2026-10-31 created in round 39 by agent L05.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T09.md`): Correct. Polar form, trace orthogonality, nondegeneracy, surjective norm and averaging rederived; $g=-2^{-c}$ confirmed directly at $c=1,2$; Gram eigenvalues $2^{-c}$, $1+2^{-c}$ recomputed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
