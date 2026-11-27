---
id: S4119
aliases: [S4119]
kind: theorem
title: Zero-penalty phantom-hub deletion, slicing on the hub at the ambient threshold, and incremental degree reset
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0001, S0047, S2342, S2343, S2620, S2621, S2669, S2880, S2882, S3020, S3783, S3797, S3906, S3971, S4117, S4171]
assumes: []
concludes: []
related: [S3021, S4115, S2346, S0023, S0622]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md, attacks/round35-repair/referee-R12.md]
referees: [attacks/round36-referee/referee-N27.md]
superseded_by:
tags: [Dicke, phantom-hub, zero-penalty-slicing, degree-reset, successor]
lean:
statement_sha: 35f97d5fb002d381
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ on $\mathbb F_2^n$ ($n\ge k\ge2$, $c_l\in\mathbb Q(i)^\times$), fix a low-flat threshold $T_*\ge k$, and let $F\subseteq\mathbb F_2^n$ be any affine flat on which the full-support high sector $F_{\mathrm{full}}^H(F)=\{l\in H:F\subseteq A_l\}$ ($s:=|F_{\mathrm{full}}^H(F)|\ge1$) satisfies
$$g_{\mathrm{full},F}^H(x)=\sum_{l\in F_{\mathrm{full}}^H(F)}c_l\tau_l(x)=0\qquad\forall x\in F.$$
Take $L(F)$, $U_{\le T_*}(F)$, $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$, $\Delta_3$ as in [[S3797]], let $F_{\mathrm{prop}}^H(F)=\{l\in H\setminus F_{\mathrm{full}}^H(F):\dim(A_l\cap F)>T_*\}$, and when $\dim F\le T_*$ read $L(F)$ as $\{l:A_l\cap F\ne\emptyset\}\setminus F_{\mathrm{full}}^H(F)$. Then:

1. **(Deletion.)** The $s$ pieces of $F_{\mathrm{full}}^H(F)$ cancel to zero everywhere on $F$, leaving the exact proper-subflat decomposition
   $$\mathbf 1_{F\cap\Lambda_k}(x)=\sum_{l\in L(F)}c_l\tau_l(x)\mathbf 1_{A_l\cap F}(x)+\sum_{l\in F_{\mathrm{prop}}^H(F)}c_l\tau_l(x)\mathbf 1_{A_l\cap F}(x)\qquad(\forall x\in F),$$
   with $|L(F)|+|F_{\mathrm{prop}}^H(F)|\le M-s$. In particular, if $F_{\mathrm{prop}}^H(F)=\emptyset$, then $F\cap\Lambda_k\subseteq U_{\le T_*}(F)$ and $|F\cap\Lambda_k|\le|L(F)|D_k(T_*)$ for all $\dim F\ge0$.

2. **(Slicing at the ambient threshold.)** At $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$, $a_N=\lceil\log_2\binom nk\rceil$,
   $$|F\cap\Lambda_k|\le|L(F)|D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k)\le(M-s)D_k(T_*)+h_{\mathrm{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))\setminus U_{\le T_*}(F)}(k),$$
   and at $e_{\mathrm{sh}}=0$,
   $$|F\cap\Lambda_k|\le|L(F)|D_k\big(a_N-1+\lceil\tfrac{5k}2\rceil\big)+h_{\mathcal E_2(F_{\mathrm{prop}}^H(F))}(k),$$
   with $\mathcal E_2$ of [[S2669]] on $F$. Every point of $\mathrm{Ov}_r(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$ has ambient high multiplicity $\ge s+r$ in $H$ and ambient deep multiplicity $\ge|F_{\mathrm{full}}^{\mathrm{deep}}(F)|+r$ in $H_{\mathrm{deep}}$.

3. **(Incremental degree reset.)** For every affine subflat $F'\subseteq F$, $F_{\mathrm{full}}^H(F)\subseteq F_{\mathrm{full}}^H(F')$ and
   $$g_{\mathrm{full},F'}^H(x)=\sum_{l\in\Delta F^H(F'\gets F)}c_l\tau_l(x)\quad(\forall x\in F'),\qquad\Delta F^H(F'\gets F):=F_{\mathrm{full}}^H(F')\setminus F_{\mathrm{full}}^H(F).$$
   So on $F'$ the non-zero indicator $P_{\mathrm{full},F'}^{\ne0}$ depends only on the $\Delta s:=|\Delta F^H(F'\gets F)|$ incremental pieces and has degree $\le3(\Delta s-1)$.

## Description

Narrow successor of S3021: its clauses 1, 2(a), 2(b) and 3. Everything here was refereed in S3021 (`attacks/round35-repair/referee-R12.md`, Minor), and the proof is route 37 Theorem 2.1 unchanged.

What was wrong. Clause 2(c) of S3021, its third display, applies S2624(2) on $F$ with the family on $F_{\mathrm{prop}}^{\ge e_{\mathrm{sh}}+3}(F)$. S2624(2) is refuted in that form at $\mu_0\ge3$ (`attacks/round36-referee/referee-N05.md`, example E3). The display is unproved at $\mu_0\ge3$. It is dropped, not corrected: no live user cites it. The corrected form would be S4115 on $F$ with the family on $F_{\mathrm{prop}}^{\mathrm{deep}}(F)$, and it can be carded if a user needs it. S2420 is gone: the count on low flats is S0065, as in the route.

What changed besides. $a_2$ is written $a_N$, by S3906 and S2669. S2643 is S4117. R12's reading of $L(F)$ for $\dim F\le T_*$ is in the Statement, and $F_{\mathrm{prop}}^H$ is defined.

Live users: S3885 and S3888 take the first display of clause 2, S3887 the second, and S3022, S3025, S3889 the phantom identity with clauses 1 to 3. None takes the third display.

## Evidence

- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 2.1.
- `attacks/round35-repair/referee-R12.md`, S3021.
- `attacks/round35-repair/W2-A-report.md`, S3783 re-point for the closure on $F$.

## History

- 2026-10-30 created in round 36 by agent Z4 as narrow successor of S3021.
- 2026-10-30 attacks/round36-referee/Z4-report.md: narrow successor of S3021.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N27.md`): Minor. Clauses 1, 3: substitution and S2620(1). Clause 2: sealed S2880, S2669 concern $\Lambda_k$ on $\mathbb F_2^n$, not $F\cap\Lambda_k$ on $F$; their point steps need only $\mathbf 1(x)\in R$, then S3783 closes. |
- 2026-10-30 S0052 is reached only through S3783 (N27); the low count is Lemma 2.1, S4171(1); attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
