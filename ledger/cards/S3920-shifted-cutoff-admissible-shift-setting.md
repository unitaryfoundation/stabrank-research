---
id: S3920
aliases: [S3920]
kind: definition
title: Shifted-cutoff setting - closure threshold, admissible shift, defect locus, 3-cell branches and hulls
status: stated
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2240, S2342]
assumes: []
concludes: []
related: [S3080, S3090, S3621, S3624, S2643]
proofs: []
referees: []
superseded_by:
tags: [shifted-cutoff, definition, 2-adic, successor]
lean:
statement_sha: ffb74961bb12c8e7
---

## Statement

Let $n\ge k\ge2$ and let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)^\times$. Put $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, $e_l=-v_\varpi(c_l)$. Fix integers $e_{\mathrm{cut}}\ge0$ and $T_*\ge k$, and take $L,H,U_{\le T_*},H_{\mathrm{deep}}$ as in S2240 at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$. Put $H_{\mathrm{top}}=\{l\in H:e_l\ge e_{\mathrm{cut}}+3\}$, and for $x\in\mathbb F_2^n$ put $J(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$ and write $\mathrm{Ov}_m(S)=\{x:|\{l\in S:x\in A_l\}|\ge m\}$. Every piece of $H_{\mathrm{deep}}$ is normalized, $c_l=\varpi^{-e_l}(1+\varpi^3r_l)$ with $r_l\in R$ (S2342(1)).

**Threshold.** $a_\#:=\min(k,\lceil\log_2\binom nk\rceil)$ and $T^\flat(k,e_{\mathrm{cut}}):=a_\#-1+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$.

**Admissible shift.** A map $d:H\to\mathbb Q(i)$ such that (a) $d_l=0$ for $l\in H\setminus H_{\mathrm{top}}$; (b) $\tilde c_l:=c_l-d_l\in\varpi^{-e_{\mathrm{cut}}}R$ for $l\in H_{\mathrm{top}}$; (c) $d_l=d_{l'}$ whenever $l,l'\in H_{\mathrm{top}}$ and $J(x)=\{l,l'\}$ for some $x\notin U_{\le T_*}$.

**Defect locus.** $\Delta_d:=\sum_{l\in H}d_l\tau_l\mathbf 1_{A_l}$ and $\mathcal E(d):=\{x\in\mathbb F_2^n\setminus U_{\le T_*}:\Delta_d(x)\ne0\}$.

**Branches.** For each $T=\{l_1,l_2,l_3\}\subseteq H_{\mathrm{deep}}$ with $e_{l_1}=e_{l_2}\ge e_{\mathrm{cut}}+3$ and $e_{l_1}>e_{l_3}$, fix the order of $l_1,l_2$. For $\zeta\in\mu_4$ let $\Omega_{T,\zeta}:=\{x\notin U_{\le T_*}:J(x)=T,\ \tau_{l_2}(x)=\zeta\tau_{l_1}(x)\}$. If $\Omega_{T,\zeta}\ne\emptyset$, $(T,\zeta)$ is a branch, with hull $F(T,\zeta):=\mathrm{aff}_{\mathbb F_2}\Omega_{T,\zeta}\subseteq A_T$. $\mathcal B$ is the set of branches.

## Description

Common vocabulary of the successors of route 40 (S3921-S3934). It replaces the objects of the sealed S3080, whose $T_*$ was a hull parameter with $L$ the whole index set, a form refuted by CE-A of `attacks/round35-repair/referee-R15.md`.

The threshold is a dimension cutoff on pieces, as in route 40. $T^\flat$ is $T_*(e_{\mathrm{sh}}+2)$ of S3624 at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$: the closure threshold of S3621 at depth $e_{\mathrm{cut}}+2$. It replaces the route's undefined $a_{N_{\mathrm{eff}}}$. Results are stated for every $T_*\ge T^\flat$, which covers $a_N-1+\lceil\frac k2(e_{\mathrm{cut}}+5)\rceil$ with $a_N=\lceil\log_2\binom nk\rceil$.

$\Omega_{T,\zeta}$ is the set of S3750 at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$, with $J(x)=T$ meaning $x\in C_T^{\mathrm{deep}}$. The sign convention is the route's: $\tilde c=c-d$. Cards S3085, S3086 use $c'=c+d$.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 0.

## History

- 2026-10-30 created in round 35 by agent W2-H.
