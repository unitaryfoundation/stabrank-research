---
id: S4010
aliases: [S4010]
kind: definition
title: Layer-cell setting - puncture union, upward flat, cell exponent, half-density threshold
status: stated
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S2621, S2781, S3760, S4090]
assumes: []
concludes: []
related: [S3200, S3201, S3205, S2782, S2784]
proofs: []
referees: []
superseded_by:
tags: [round35, layer-cell-hull, definition, grassmannian-slicing]
lean:
statement_sha: ab06949abc89ad90
---

## Statement

Work in the setting of [[S3760]]: the decomposition $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ with $L$, $H$, $U_{\le T_*}$, $A_T$, $C_T^H$, $g_T^H$, $P_T^{\ne0}$ of [[S2621]], and $\Omega_T^\circ$, $F_*(T)$ of [[S3760]]; take $n\ge k\ge1$, $T_*\ge k$ and $c_l\in K=\mathbb Q(i)$. For $\emptyset\ne T\subseteq H$ put
$$\mathcal P_T:=U_{\le T_*}\cup\bigcup_{l\in H\setminus T}A_l,$$
and when $\Omega_T^\circ\ne\emptyset$ put $d_*(T):=\dim F_*(T)$ and $r_1(T):=|\{i:y_i=1\ \forall y\in F_*(T)\}|$.

1. **Upward flat.** For an affine flat $F$ and $x_0\in F\cap\Lambda_k$: $F^\uparrow(x_0):=\{y\in F:y_i=1\ \forall i\in\mathrm{supp}(x_0)\}$. An affine flat $E\ni x_0$ is *singleton-pinned at $x_0$* if $E\cap\Lambda_k=\{x_0\}$.
2. **Cell exponent.** A real $b\ge0$ is a *cell exponent of $T$ on* an affine flat $F\subseteq A_T$ if $|F\cap\mathcal P_T|\ge2^{\dim F-b}-|F\cap\Lambda_k|$.
3. **Hybrid exponent.** With $\rho_T(F)$, $\tilde r_\lambda(T,F)$ of [[S2781]], for $m=|T|$: $b^*(T,F):=0$ if $m=1$, $:=2$ if $m=2$, and for $m\ge3$
$$b^*(T,F):=\min\Big(2(\rho_T(F)-1)+\tilde r_\lambda(T,F),\ 12\sqrt{\rho_T(F)\log_2(2\rho_T(F))}\Big).$$
Also $b^*(1):=0$, $b^*(2):=2$, $b^*(m):=\min\big(3(m-1),12\sqrt{m\log_2(2m)}\big)$ for $m\ge3$.
4. **Half-density threshold.** For real $b\ge0$ and integer $j\ge0$, with $D_j$ of [[S2420]]: $d^+(b,j):=\min\{d\in\mathbb N:2^{d-b-1}>D_j(d)\}$.
5. **Deep data at $e_{\mathrm{sh}}=0$.** $e_l:=-v_\varpi(c_l)$, $H_{\mathrm{deep}}:=\{l\in H:e_l\ge1\}$, and every $l\in H_{\mathrm{deep}}$ is $\varpi^3$-normalized by [[S2342]](1): $c_l=\varpi^{-e_l}(1+\varpi^3r_l)$, $r_l\in R=\mathbb Z_{(2)}[i]$. For $l_1,l_j\in T$, on $A_T$: $\overline{\tau_{l_1}}\tau_{l_j}=i^{\tilde\lambda_{1j}}(-1)^{\tilde q_{1j}}$ with bits $\tilde\lambda_{1j}$ affine and $\deg_{\mathbb F_2}\tilde q_{1j}\le2$ ([[S2781]](1)).

## Description

Replaces the setting of S3200-S3205, which used objects defined nowhere: a "gap-free canonical hyperplane realization", $H_{\le T_*}$, and the threshold $d_{\mathrm{tr}}$ (not in S2783, not in route 46). The thresholds of route 46 are $d^+$ of item 4: $d^+(b,j)$ is what S2782 calls $d^+_{\mathrm{SL-RM}}$, with $D_j$ in place of $D_k$.

Three facts are used without comment on later cards. For $F\subseteq A_T$: $F\setminus\mathcal P_T=F\cap(C_T^H\setminus U_{\le T_*})$, and $g_T^H=\mathbf 1_{\Lambda_k}$ there. $F^\uparrow(x_0)$ is singleton-pinned at $x_0$, and $\mathrm{codim}_{F_*(T)}F_*(T)^\uparrow(x_0)\le k-r_1(T)$. If $2^{d-b-1}>D_j(d)$ then $2^{d+1-b-1}>2D_j(d)\ge D_j(d+1)$, so the inequality of item 4 holds for every $d\ge d^+(b,j)$. A cell exponent stays one when increased.

$\mathcal P_T$ contains every high piece, shallow ones too. This is what makes the sets of item 2 right: the cards of route 46 wrote $\mathrm{Ov}_{|T|+1}(H_{\mathrm{deep}})$, but on a shallow high piece $g_T^H\ne\mathbf 1_{\Lambda_k}$. When $H=H_{\mathrm{deep}}$ the two agree.

The upward flat is the object S3200 and S3201 call "$F\cap E^{(0)}(x_0)$"; $A_T^\uparrow(x_0)$ is $E_{\ker}^{(0)}(x_0)$ of S3240, and the route's $E_*^{(0)}(x_0)$ is a subflat of $F_*(T)^\uparrow(x_0)$.

## Evidence

Route 46 section 1 for the objects; `attacks/round35-repair/referee-R19.md`, `attacks/round35-repair/referee-R20.md` for what the sealed cards left undefined.

## History

- 2026-10-30 created in round 35 by agent W2-L.
- 2026-10-30 attacks/round36-referee/Z2-report.md: S2420 gives only the definition of $D_j$; the sealed citation means S4090, same definition.
