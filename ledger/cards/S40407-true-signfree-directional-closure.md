---
id: S40407
aliases: [S40407]
kind: theorem
title: True Sign-Free Directional Closure (Theorem TDAC) - kills locally-linear obstruction of S37745 with sign-free and radius-only annulus law in delta_B (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S35820, S36660, S36780, S36820, S37300, S37745, S40400, S40603, S40406]
assumes: []
concludes: []
related: [S37382, S37880, S40401, S40409]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: [attacks/round62-dicke-beyond-32-25/06-referee-01.md]
superseded_by:
tags: [W-state, product, closure, directional, sign-free, NORM-BASED]
lean:
statement_sha: d2e75f7c3b77d12f
---

## Statement

In the setting of Theorem AC ([[S37382]]) after a Lemma F ([[S37300]]) frame change on $[N_q]\setminus B'$ (renaming $B'$ to $B$, so $A_u=\mathbb F_2^{N_q}$, $|B|=\pi_u$, $R=[N_q]\setminus B$, and $Q_v\in\mathrm{Stab}(u)$ is the unique stabilizer of $u$ with $X$-part $(v,0)$ for $v\in\mathbb F_2^B$), define for each $w\in T$: $\delta_B(w)=\mathrm{codim}_{\mathbb F_2^B}(I_w(u)\cap\mathbb F_2^B)$ and $\delta_B^{\pm}(w)=\mathrm{codim}_{\mathbb F_2^B}(\{v\in\mathbb F_2^B:Q_vw=\pm w\})\in\{\delta_B(w)-1,\delta_B(w)\}$.
(1) $\delta_B(w)=c_B(w)+\mathrm{rank}(\beta_w^{(BB)})+\mathrm{rank}(M_w)+\eta_w=\ell_B(w)+\mathrm{rank}(M_w)+\eta_w$ ($\eta_w\in\{0,1\}$), where $c_B(w)=\mathrm{codim}_{\mathbb F_2^B}(V_w\cap\mathbb F_2^B)$, $\beta_w^{(BB)}=\beta_w|_{V_w\cap\mathbb F_2^B}$, and $M_w:\mathrm{rad}(\beta_w^{(BB)})\times\pi_R(V_w)\to\mathbb F_2$ is the cross-block pairing of $\beta_w$.
(2) Let $\rho\ge0$ be an integer, $N=\{w\in T:\delta_B(w)\le\rho\}$, $n=|N|$, $J_B^{\pm}(N)=\{v\in\mathbb F_2^B:Q_vw=\pm w\ \forall w\in N\}$, $t_K=\lceil\sqrt{2\log_2(4K)}\rceil+1$, and $H_n^{\mathrm{dir}}=\lfloor\Lambda(K)+\log_2n\rfloor+t_K$. If either $\mathrm{codim}_{\mathbb F_2^B}(J_B^{\pm}(N))\le\pi_u-\lfloor\log_2n\rfloor-2$ or $\rho\le\pi_u-\lfloor\log_2n\rfloor-2$, then some $v\in T$ satisfies $\rho<\delta_B(v)\le\rho+H_n^{\mathrm{dir}}$.
(3) If $u=\alpha\otimes\beta$ across $A|\bar A$ ($B\subseteq A$, product frame), every $w=(P_A\alpha)\otimes\beta'$ ($P_A$ any Pauli on $A$, $\beta'$ arbitrary on $\bar A$) has $\delta_B^{\pm}(w)=0$; and for any ordering $w_0=u,w_1,\dots,w_{n-1}$ of $N$ with parent map $p(i)<i$, $\mathrm{codim}_{\mathbb F_2^B}(J_B^{\pm}(N))\le\sum_{i=1}^{n-1}\min(\delta_B^{\pm}(w_i),\delta(w_{p(i)},w_i))$.

## Description

Resolves the locally-linear obstruction of directional closure [[S37745]](b). Whereas [[S37745]](b) could only force a term with $\delta_B>\rho$ and $\ell_B<\rho+H_n$ (leaving locally-linear far terms with small $\ell_B$ and huge cross-block rank $\mathrm{rank}(M_w)$ as an obstruction), Theorem TDAC proves a clean, obstruction-free additive annulus law directly in $\delta_B$, with sign-free and radius-only budgets.

Proof: applying diagonal Clifford $D_u^{-1}$ sends $u\mapsto|+\rangle^{\otimes N_q}$ and $Q_v\mapsto X_B^v\otimes I_R$, preserving $Y_B$. On each codimension-2 face $W=\{x_a=x_b=1\}$ ($a\ne b\in B$), contracting $\langle 1_a1_b|$ via [[S40405]](a) gives $\delta_E^{\pm}(g_w|_W)\ge\delta_B^{\pm}(w)-4\ge\delta_B(w)-5$. Block-Directional Lemma Q ([[S40406]]) kills $f=\sum_{w\in N}c_wg_w$ on $Y_B$, and [[S40400]] extends $f\equiv0$ to $\mathbb F_2^{N_q}$ under either budget, contradicting zero-sum freeness. Shared-$B$-factor terms (and their $B$-Pauli twists) sit at $\delta_B^{\pm}=0$ and are jumped over at $\rho=0$. Annulus width remains $K^{1/2+o(1)}$, so like [[S40401]] it is silent above $K\gtrsim\pi_u^2$ and subject to [[S40409]]. NORM-BASED via [[S40406]] ([[S36820]], [[S2303]](2)).

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.5 (Theorem 1.8).

## History

- 2026-11-25 created in round 62 by line 01.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
