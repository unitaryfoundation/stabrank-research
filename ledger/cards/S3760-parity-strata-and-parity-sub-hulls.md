---
id: S3760
aliases: [S3760]
kind: definition
title: in-layer set, parity strata, parity sub-hulls and anchor data of an active cell
status: stated
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2620, S2621]
related: [S2981]
proofs: []
referees: []
superseded_by:
tags: [project-b, parity-sub-hull, anchor-difference, definition]
statement_sha: 9f681b1d7d6f4ca4
---

## Statement

In the setting of [[S2621]], let every $\tau_l$ be a Clifford phase $A_l\to\mu_4$ as in [[S2620]], and write $\tau_l=\kappa_l\,i^{\lambda_l}(-1)^{q_l}$ on $A_l$ with $\kappa_l\in\mu_4$, $\lambda_l:A_l\to\mathbb F_2$ affine-linear (read as $0,1$ in the exponent) and $q_l:A_l\to\mathbb F_2$ of degree $\le2$. Let $T=\{l_1,\dots,l_m\}\subseteq H$ with $m\ge1$. The labelling is arbitrary unless a card orders it; $l_1$ is the reference piece.

- The in-layer set is $\Omega_T^\circ:=(C_T^H\setminus U_{\le T_*})\cap\Lambda_k$. The cell $T$ is active if $\Omega_T^\circ\ne\emptyset$. Then $F_*(T):=\mathrm{aff}_{\mathbb F_2}(\Omega_T^\circ)$.
- For $a=(a_2,\dots,a_m)\in\mathbb F_2^{m-1}$ the parity stratum is $\Omega_{T,a}^\circ:=\{x\in\Omega_T^\circ:\lambda_{l_j}(x)\oplus\lambda_{l_1}(x)=a_j\ (2\le j\le m)\}$. When it is nonempty, its parity sub-hull is $F_*(T,a):=\mathrm{aff}_{\mathbb F_2}(\Omega_{T,a}^\circ)$, of dimension $d_*(T,a)$.
- An anchor is a point $x_0\in\Omega_{T,a}^\circ$. Its data are $\eta_0:=\overline{\tau_{l_1}(x_0)}\in\mu_4$ and $\zeta_{1j}^*:=\overline{\tau_{l_1}(x_0)}\,\tau_{l_j}(x_0)\in\mu_4$ for $2\le j\le m$.
- $D_T^*:=\deg_{\mathbb F_2}(P_T^{\ne0}|_{F_*(T)})$ and $D_T^*(a):=\deg_{\mathbb F_2}(P_T^{\ne0}|_{F_*(T,a)})$, with $P_T^{\ne0}$ as in [[S2621]].
- When $c_{l_j}\in\mathbb Q(i)$, $e_j:=-v_\varpi(c_{l_j})$, with $\varpi=1+i$, $R=\mathbb Z_{(2)}[i]$.

## Description

The vocabulary of route 35 section 2, stated once so that S3761-S3775 can be short. It replaces the setup paragraph of [[S2981]], whose "level-depth exponents" occur in no other card and whose citations (S2101, S2420, S2620) do not define them; here $e_j$ is the 2-adic depth of the coefficient, as the route has it.

$\Omega_T^\circ$ is the in-layer set of route 35. Route 36 and route 26 use the same symbol for $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, and S2980's sealed text drops $\cap\Lambda_k$ (referee R11). This card fixes the route-35 meaning. Any cell in S3761-S3775 is in this sense.

The constants in $\lambda_l$ are a choice: replacing $\lambda_l$ by $\lambda_l\oplus1$ moves $\kappa_l$ and $q_l$, and shifts $a$ by a constant vector. The strata are unchanged as sets, only their labels.

## Evidence

Route 35 section 1 (lines 61-68) and Theorem 2.1 preamble (lines 125-127): `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`.

## History

- 2026-10-30 created in round 35 by agent recard-35 from route 35, to replace the setup of S2981.
