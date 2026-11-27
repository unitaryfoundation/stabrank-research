---
id: S3987
aliases: [S3987]
kind: theorem
title: Anchor nullvector law and unit indicators on a parity sub-hull for an arbitrary expansion of the cell sum
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3760, S3761, S3970]
assumes: []
concludes: []
related: [S3380, S3762, S3763, S3381]
proofs: [attacks/round35-repair/W2-J-note.md#sec-8]
referees: [attacks/round36-referee/referee-N44.md]
superseded_by:
tags: [round35, Dicke, anchor-difference, nullvector-law, unit-modulus-indicator]
lean:
statement_sha: cf645028f3fc618e
---

## Statement

In the setting of [[S3760]] and [[S3970]], let $T$ be active, $\Omega_{T,a}^\circ\ne\emptyset$, $x_0\in\Omega_{T,a}^\circ$, and let $E$ be an affine flat with $x_0\in E\subseteq F_*(T,a)$. Let $I=\{l_1,\dots,l_m\}\subseteq T$ (the labelling of [[S3760]] chosen so that this holds) and $b_{l_j}\in\mathbb C$ with $g_T^H|_E=\sum_{j=1}^mb_{l_j}\tau_{l_j}|_E$. With $\eta_0$, $\zeta_{1j}^*$ of [[S3760]] and $\hat q_{1j}$ of [[S3761]] put
$$\Sigma(x):=\sum_{j=2}^m\hat q_{1j}(x)\,b_{l_j}\zeta_{1j}^*,\qquad\mathcal U(\eta_0):=\frac{\eta_0-\mu_4}2=\{0,\ \eta_0,\ \varpi^{-1}\eta_0,\ i\varpi^{-1}\eta_0\}.$$
Then for every $x\in E$:

1. $\overline{\tau_{l_1}(x)}\,g_T^H(x)=\eta_0-2\Sigma(x)$.
2. $g_T^H(x)\in\mu_4\iff\Sigma(x)\in\mathcal U(\eta_0)$; and if all $b_{l_j}\in\mathbb Q(i)$, then $v_\varpi(g_T^H(x))=0\iff v_\varpi(\Sigma(x))\ge-1$.
3. $P_T^{\in\mu_4}|_E$, $P_T^{\ne0}|_E$, and $P_T^{\in R^\times}|_E$ when it is defined, are functions of $(\hat q_{12},\dots,\hat q_{1m})|_E$, so of $\mathbb F_2$-degree at most $2(m-1)$.
4. If $x\in\Omega_{T,a}^\circ$, then $\Sigma(x)=\frac12(\eta_0-\overline{\tau_{l_1}(x)})\in\mathcal U(\eta_0)$; if $x\in(C_T^H\setminus U_{\le T_*})\setminus\Lambda_k$, then $\Sigma(x)=\frac12\eta_0$.
5. If $b_{l_j}\in\mathbb Q(i)$ for all $j$ and $v_\varpi(\Sigma(x))\ne-1$ on $E\cap\Omega_{T,a}^\circ$, then all $\lambda_{l_j}$ are constant on $\mathrm{aff}_{\mathbb F_2}(E\cap\Omega_{T,a}^\circ)$. If $\hat q_{1j}=0$ for all $j$ on $E\cap\Omega_{T,a}^\circ$, then every $\tau_{l_j}$ is constant on $E\cap\Omega_{T,a}^\circ$.

## Description

What the proof of route 07 Theorem 1.1 ([[S3380]]) proves. Three defects of the sealed S3380 are removed. It takes $I\subseteq T_{\mathrm{red}}$ from S3160(2), which is false. It writes $g_T^H=\sum_jc_{l_j}\tau_{l_j}$ on a minimal basis, where the true coefficients are the $\hat c$ of [[S3972]]. Its explicit list for $\mathcal U(\eta_0)$ has $-i\varpi^{-1}\eta_0$ where $i\varpi^{-1}\eta_0=\frac{1+i}2\eta_0$ belongs.

Nothing here needs $m=\rho_{\mathrm{eff}}$. Taking $I=T$, or $I=T_{\mathrm{red}}$ with [[S3971]](3), $b_l=c_l$, is the use made by S3381-S3383, whose $m$ can exceed $\rho_{\mathrm{eff}}$. Taking $I=I_E(T)$ of [[S3972]] gives degree $2(\rho_{\mathrm{eff}}(T,E)-1)$, the bound S3385 quotes.

## Evidence

`attacks/round35-repair/W2-J-note.md` Section 8; route 07 Theorem 1.1 and proof, `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md`.

## History

- 2026-10-30 created in round 35 by agent W2-J as the corrected form of S3380.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N44.md`): Correct. All five clauses follow from S3761 and S2621(1) at the anchor; the set list, the valuation dichotomy and the degree bound were recomputed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
