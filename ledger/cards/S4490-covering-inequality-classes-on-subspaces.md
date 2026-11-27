---
id: S4490
aliases: [S4490]
kind: theorem
title: covering inequality - the classes of a full-support decomposition of delta_0 satisfy sum 2^rank_Z(B_j + B) >= 2^dim Z for every subspace Z and form B, with a depth refinement
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001]
assumes: []
concludes: []
related: [S1481, S2107, S4260]
proofs: [attacks/round39-fullsupport/L05-note.md]
referees: [attacks/round39-fullsupport/referee-T09.md]
superseded_by:
tags: [full-support, quadratic-phases, rank-distance, depth, round39]
lean:
statement_sha: 0074e259a97496c2
---

## Statement

A normalised phase on an $\mathbb F_2$-space is $\phi(x)=i^{\sum_kc_kx_k}(-1)^{\sum_{k<l}d_{kl}x_kx_l}$, $c_k\in\mathbb Z_4$, $d_{kl}\in\mathbb F_2$. Its class is the symmetric matrix $B$ over $\mathbb F_2$ with $B_{kk}=c_k\bmod2$, $B_{kl}=d_{kl}$; then $\phi(x\oplus y)=\phi(x)\phi(y)(-1)^{x^TBy}$. For a subspace $Z$ let $\mathrm{rk}_Z(C)$ be the rank of the form $C$ restricted to $Z$.

Let $\delta_0=\sum_{j\le s}c_j\phi_j$ on $\mathbb F_2^n$, with $\phi_j$ normalised phases of classes $B_j$. Let $Z\le\mathbb F_2^n$, $d=\dim Z$, $B\in\mathrm{Sym}_n(\mathbb F_2)$, and $\rho_j=\mathrm{rk}_Z(B_j+B)$. Then:

1. $\sum_{j\le s}2^{\rho_j}\ge2^d$.
2. Some $j$ has $d-\rho_j\le\log_2s$.
3. If all $c_j\in\mathbb Q(i)$ and $D_j=-v_\pi(c_j)$, $\pi=1+i$, then $\sum_{j:\ \rho_j\ge2d-D_j}2^{\rho_j}\ge2^d$. In particular some $j$ has $\rho_j\ge2d-\max_iD_i$.

## Description

Multiply by the conjugate of a phase of class $B$, which fixes $\delta_0$, and restrict to $Z$. Each term becomes a phase on $Z$ of class $(B_j+B)|_Z$. Such a phase has at most $2^{\rho_j}$ nonzero Fourier coefficients, each sum $\sum_z\theta(z)\xi(z)$ being $0$ or a unit times $\pi^{2d-\rho_j}$. Since $\sum_z\delta_0(z)\xi(z)=1$ for every character $\xi$ of $Z$, the spectra cover $\widehat Z$, and valuations select which terms are needed.

Clause 1 at $Z=\mathbb F_2^n$, $B=0$ is S4487 of line L04 of the same round. The freedom in $Z$ and $B$ is what gives S4491. Taking $Z=\mathbb F_2^n$: every reference form $B$ has a class at rank distance at least $n-\log_2s$. For layers, pin $k$ coordinates to 1 and apply this on the other $n-k$ (S4499).

Tests: $n=1$, equality. $n=2$, $\delta_0=\frac12(1+(-1)^{x_1+x_2+x_1x_2})$: clause 3 selects only the second term, with equality.

## Evidence

`attacks/round39-fullsupport/L05-note.md`, Sections 0 and 2.

## History

- 2026-10-31 created in round 39 by agent L05.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T09.md`): Correct. (0.1), Gauss-sum modulus and $\pi$-valuation, covering of $\widehat Z$ and ultrametric selection all rederived; $d=0$, $c_j=0$, $n=1,2,3$ recomputed; clause 1 agrees with sealed S4487. |
- 2026-10-31 Round 39 line report, with what failed and why: `attacks/round39-fullsupport/L05-report.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
