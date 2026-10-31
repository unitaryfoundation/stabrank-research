---
id: S3870
aliases: [S3870]
kind: definition
title: punctured deep cell in all of F_2^n, ambient-low locus, and phase atoms of a leader pair
status: stated
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2240, S3000, S4080]
related: [S3001, S2802, S3760]
proofs: []
referees: []
superseded_by:
tags: [project-b, leader-pair, phase-atom, definition]
statement_sha: 11adb6e566587811
---

## Statement

In the setting of [[S2240]], let $c_l\in\mathbb Q(i)$, let $\tau_l=\kappa_l\,i^{\lambda_l}(-1)^{q_l}$ on $A_l$ with $\kappa_l\in\mu_4$, $\lambda_l$ affine, $\deg q_l\le2$, and $e_l:=-v_\varpi(c_l)$, $\varpi=1+i$, $R=\mathbb Z_{(2)}[i]$. For $x\in\mathbb F_2^n$ let $T_{\mathrm{deep}}(x):=\{l\in H_{\mathrm{deep}}:x\in A_l\}$ and $\mathrm{Ov}_r(H_{\mathrm{deep}}):=\{x:|T_{\mathrm{deep}}(x)|\ge r\}$.

- For $T\subseteq H_{\mathrm{deep}}$: $A_T:=\bigcap_{l\in T}A_l$, $C_T^{\mathrm{deep}}:=\{x:T_{\mathrm{deep}}(x)=T\}$, and $\Omega_T^\circ:=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, a subset of $\mathbb F_2^n$, not of $\Lambda_k$.
- For $|T|=3$ with $\Omega_T^\circ\ne\emptyset$, ordered $e_1=e_2>e_3$: $b_{12}$, $A_{T,a}$, $\Omega_{T,a}^\circ$ and $\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}},T_*)\setminus U_{\le T_*}$ are as in [[S3000]], with this $\Omega_T^\circ$.
- A leader pair is $\{l_1,l_2\}\subseteq H_{\mathrm{deep}}$ with $e_1=e_2\ge e_{\mathrm{sh}}+2$ and $A_{12}:=A_{l_1}\cap A_{l_2}\ne\emptyset$. Write $c_{l_j}=\varpi^{-e_1}u_j$, $u_j\in R^\times$, and let $\zeta_{12}\in\mu_4$ be the unique element with $u_1+\zeta_{12}u_2\equiv0\pmod{\varpi^3}$.
- For $\zeta\in\mu_4$: $Q_{12}(\zeta):=\{x\in A_{12}:\overline{\tau_{l_1}(x)}\tau_{l_2}(x)=\zeta\}$, $\hat c_{12}(\zeta):=c_{l_1}+\zeta c_{l_2}$, $e_{12}(\zeta):=-v_\varpi(\hat c_{12}(\zeta))$, with $e_{12}=-\infty$ if $\hat c_{12}(\zeta)=0$, and $e_{\mathrm{diff}}:=e_{12}(\zeta_{12})$.
- $H_{12}^{\mathrm{even}}:=Q_{12}(\zeta_{12})\sqcup Q_{12}(-\zeta_{12})$, $H_{12}^{\mathrm{odd}}:=Q_{12}(i\zeta_{12})\sqcup Q_{12}(-i\zeta_{12})$.
- $\mathcal T_3(l_1,l_2):=\{l_3\in H_{\mathrm{deep}}\setminus\{l_1,l_2\}:\Omega_{\{l_1,l_2,l_3\}}^\circ\ne\emptyset\}$.

## Description

The vocabulary of routes 26 and 36, stated once. $\Omega_T^\circ$ is the full punctured cell, off-layer points included. Route 35 and [[S3760]] use the same symbol for the in-layer part. The two must not be mixed: the pairing behind [[S3000]](3) needs identities on all of $\mathbb F_2^n$ (R11, last section).

$\zeta_{12}$ exists and is unique for any units: $(R/\varpi^3)^\times$ has four elements and $\mu_4$ injects into it, since $v_\varpi(1-\zeta)\le2$ for $\zeta\in\mu_4\setminus\{1\}$. So the mod $\varpi^3$ condition is a definition, not a hypothesis. S3001 stated it mod $\varpi^2$, which does not determine $\zeta_{12}$ (R11: $c_{l_1}=c_{l_2}=\varpi^{-e}$ with $\zeta_{12}=1$ gives $e_{12}(-\zeta_{12})=-\infty$). This is S2401's $\zeta_{12}$.

$H_{12}^{\mathrm{even}},H_{12}^{\mathrm{odd}}$ are the two level sets of $\lambda_{l_1}\oplus\lambda_{l_2}$ on $A_{12}$, because the phases at $\pm\zeta$ have the same parity. Each is empty, a hyperplane of $A_{12}$, or all of $A_{12}$.

The coefficients may be taken in $\mathbb Q(i)$ without loss for any decomposition with the same pieces (`attacks/round24-k5/07-referee-04.md` section 2.1 item 1).

## Evidence

`attacks/round31-argon/26-point-anchored-hyperplane-ov3.md` lines 71-77; `attacks/round31-argon/36-leader-pair-absorption-k3-k5.md` lines 51-58, 107-108.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E. Fixes the setting that S3000, S3001, S3003 leave implicit.
- 2026-10-30 attacks/round36-referee/Z1-report.md: ordering and $\zeta_{12}$ are as in S4080.
