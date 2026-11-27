---
id: S3847
aliases: [S3847]
kind: theorem
title: Depth 2 ceil(log2 m) on isotropic coset hulls with a separating subflat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2240, S2262, S2940, S4192]
assumes: []
concludes: []
related: [S2951, S0424, S2107]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md#thm-62]
referees: [attacks/round37-referee/referee-R28.md]
superseded_by:
tags: [isotropic-coset, depth-ceiling, successor]
lean:
statement_sha: 185e2209561a3fcd
---

## Statement

In the setting of `S2240` and `S2940`, let $(T,a)$ be a realized fibre with $|T|=m\ge3$. Let $U_{T,a}\le\mathrm{dir}(F_*(T,a))$ be a common isotropic subspace for the polar forms $\{B_{q_l}\}_{l\in T}$ on $F_*(T,a)$. For a coset $\beta$ of $U_{T,a}$ in $F_*(T,a)$ let $\Omega_{T,a,\beta}^\circ:=\Omega_{T,a}^\circ\cap\beta$, and suppose $F_*(T,a,\beta):=\mathrm{aff}_{\mathbb F_2}(\Omega_{T,a,\beta}^\circ)$ contains a subflat $W$ of dimension $\lceil\log_2m\rceil$ on which the characters $\overline{\tau_{l_1}}\tau_l$ $(l\in T)$ are pairwise non-proportional, with $W\subseteq\Omega_{T,a,\beta}^\circ$, or with $|W\setminus\Omega_{T,a,\beta}^\circ|=1$ and $m$ odd. Then $t_{\mathrm{deep}}|_{\Omega_{T,a,\beta}^\circ}$ is represented by $\sum_{l\in T}f_l\tau_l$ with $f_l\in\varpi^{-(e_{\mathrm{sh}}+2\lceil\log_2m\rceil)}R$ for all $l\in T$.

## Description

Clause 1 of S2951, confirmed by R09. On a coset of $U_{T,a}$ the relative phases are $\mu_4$ constants times $(-1)^{\text{affine}}$: a quadratic form with zero polar form is additive, and $\lambda_l-\lambda_{l_1}$ is constant on $A_{T,a}$. On an unpunctured separating $W$ of dimension $d$ the $\tau_l$ are orthogonal, the solution is unique, and $f_l=2^{-d}\sum_{x\in W}\overline{\tau_l(x)}\,t_{\mathrm{deep}}(x)$; `S2240`(1) gives the depth. `S2165`(3) handles the odd single-point case.

Dropped from the root: "every high-dimension isotropic coset hull is pruned at zero closure cost". The proof shows disjointness only. The depth is available only on hulls with the separating subflat, and the subspaces $U_{T,a}$, $U_{S,a|_S}$ of different levels are unrelated, so no telescoping exists: lower corrections are not constant on $\Omega_{T,a,\beta}^\circ$, and S2940(3) has no coset analogue (R09). The disjointness of distinct cosets is immediate and has no user, so it gets no card. A cross-level isotropic web remains open.

## Evidence

Route 33 Theorem 6.2(1); `attacks/round35-repair/referee-R09.md`, section S2951.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 1 of S2951.
- 2026-10-30 Needs the single-point puncture at $k=\lceil\log_2m\rceil$, $m$ odd, kept in S4192(3). attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R28.md`): Minor. On $W$ the $\tau_l$ are orthogonal, so $f_l=c_l$ has the depth; odd puncture fixed by the unit $2^d-m$. Description cites refuted S2165(3) where S4192(3) is meant. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
