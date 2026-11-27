---
id: S4364
aliases: [S4364]
kind: theorem
title: Leafwise affine form of the leader-pair lock on a maximal isotropic foliation
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2342, S2860, S3680, S3681]
assumes: []
concludes: []
related: [S3354, S3689, S3904, S3905, S3693]
proofs: [attacks/round38-prove/P05-note.md#s4364]
referees: [attacks/round38-prove/referee-Q09.md]
superseded_by:
tags: [symplectic-geometry, lagrangian-foliation, quadric-atoms, leader-pair, successor, round38]
lean:
statement_sha: b03a8026e2dbcbf0
---

## Statement

In the setting of [[S2240]], with phases normalized as in [[S2342]](1), let $l_1\ne l_2\in H_{\mathrm{deep}}$ have equal depth $e_1$ and $A_{12}=A_{l_1}\cap A_{l_2}\ne\emptyset$. With $\ell_{12},\beta_{12},W_{12}^0,B_{\beta_{12}},r_{12},Q_{12}(\zeta)$ as in [[S2860]], let $Y\le W_{12}^0$ be a maximal totally isotropic subspace for $B_{\beta_{12}}$. A leaf is a coset of $Y$ in $A_{12}$.

1. $\mathrm{codim}_{W_{12}^0}Y=r_{12}$. Each non-empty fibre of $\ell_{12}$ is a disjoint union of exactly $2^{r_{12}}$ leaves, and $\beta_{12}$ is affine on each leaf.
2. Let $e_1\ge e_{\mathrm{sh}}+3$, and let $T=\{l_1,\dots,l_m\}$, $m\ge3$, be as in [[S3681]], with $J_1,m_1,m_2$ as there and $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$. For every leaf $F$, the function $\Lambda_T:=\beta_{12}\oplus\bigoplus_{j\in J_1}\ell_{1j}$ is affine on $F\cap A_T$, so each of its level sets in $F\cap A_T$ is empty, equal to $F\cap A_T$, or a hyperplane of $F\cap A_T$, and
$$\Omega_T^\circ\cap F\subseteq\{x\in F\cap A_T:\Lambda_T(x)=(1+m_1+m_2)\bmod2\}.$$
3. Each atom $Q_{12}(\zeta)$ is a disjoint union of at most $2^{r_{12}}$ affine flats, one in each leaf of a single fibre of $\ell_{12}$. If $e_1\ge e_{\mathrm{sh}}+3$, then every $T$ as in clause 2 with $m_1=0$ has $\Omega_T^\circ\subseteq Q_{12}((-1)^{1+m_2})$. So the pure cells with $m_1=0$ and a given parity of $m_2$ lie in the same at most $2^{r_{12}}$ flats, independently of $T$ and of $M$.

## Description

Successor of S3354. What was wrong. Clause 1 calls the locus an "exact $\mathbb F_2$-affine hyperplane", but $\Lambda_T$ can be constant on $F\cap A_T$: four pieces on $\mathbb F_2^n$ with constant phases $(1,i,i,-1)$ and coefficients $\varpi^{-3},\varpi^{-3},\varpi^{-2},\varpi^{-1}$ sum to $0$, have $r_{12}=0$, and the equation holds on the whole leaf. The sealed depth $e_1\ge e_{\mathrm{sh}}+2$ is too low for a containment (S3689). Clause 2 assumes locks of the refuted S3348, S3351, and "1-flat" is undefined. The cost claim has no form beyond S3693.

What survives. The foliation, the affine form of the lock on a leaf at depth $e_{\mathrm{sh}}+3$, and an $M$-free cover of the real atoms by $2^{r_{12}}$ flats, which is the true part of "zero multiplicative blow-up". For several pairs at once S3905 is the common isotropic subspace.

## Evidence

`attacks/round38-prove/P05-note.md`, sections S3354 and S4364.

## History

- 2026-10-31 created in round 38 by agent P05 as successor of S3354.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q09.md`): Correct. Maximal isotropic $Y$ has codimension $r_{12}$; polar form gives affine $\beta_{12}$ on leaves; containment is S3681; $m_1=0$ atom is S3680 with S3681. |
- 2026-10-31 Created as successor of S3354; see attacks/round38-prove/P05-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
