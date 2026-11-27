---
id: S3861
aliases: [S3861]
kind: theorem
title: Reed-Muller sandwich and layer capacity on the in-layer hull of an active cell
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2620, S2621, S3760, S4090]
related: [S2980, S2982, S3775]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-11]
referees: [attacks/round36-referee/referee-N31.md]
superseded_by:
tags: [project-b, reed-muller, affine-hull]
statement_sha: a02bfef499dba641
---

## Statement

In the setting of [[S3760]], let $T$ be active, $m=|T|$, $d_*:=\dim F_*(T)$. Then $|\Omega_T^\circ|\le h_{\Omega_T^\circ}(k)\le D_k(d_*)$, $P_T^{\ne0}|_{F_*(T)}\not\equiv0$, $D_T^*\le3(m-1)$, and
$$2^{d_*-D_T^*}\le\bigl|\mathrm{supp}(P_T^{\ne0}|_{F_*(T)})\bigr|\le|\Omega_T^\circ|+\bigl|F_*(T)\cap(U_{\le T_*}\cup U_T^H)\bigr|.$$

## Description

Route 35 Theorem 1.1(1)(a), (1)(b), (2), in the route's setting. Successor of S2980(1).

What was wrong with S2980. Its setting has "$k$-dispersion-bounded line families", with "$h_S(k)\le k$ for every $S$", which no family satisfies, and no coefficients, so $P_T^{\ne0}$ is undefined. Its $\Omega_T^\circ$ drops $\cap\Lambda_k$, and with that set the capacity claim fails: for the Fourier expansion of $\mathbf 1_{\Lambda_k}$ with $T=H$, $L=\emptyset$, one has $\Omega_T^\circ=\mathbb F_2^n$ and $|\Omega_T^\circ|=2^n>D_k(n)$ (R11). Here $\Omega_T^\circ$ is the in-layer set of [[S3760]].

Proof. $\Omega_T^\circ\subseteq F_*(T)\cap\Lambda_k$, so [[S2420]](1) bounds its size. Degree-$\le k$ monomials separate $\Lambda_k$, so $|\Omega_T^\circ|=h_{\Omega_T^\circ}(k)\le h_{F_*(T)}(k)=D_k(d_*)$, the last because degree-$\le k$ functions on a $d_*$-flat have dimension $D_k(d_*)$. By [[S2621]](1), $P_T^{\ne0}=1$ on $\Omega_T^\circ$. [[S2620]](1) on the flat $F_*(T)$ gives the degree bound, [[S2620]](3) the lower bound. A point of the support off $U_{\le T_*}\cup U_T^H$ lies in $C_T^H\setminus U_{\le T_*}$, where $P_T^{\ne0}=\mathbf 1_{\Lambda_k}$ by [[S2621]](1), so it lies in $\Omega_T^\circ$.

Sharper degree: [[S3775]] has $D_T^*\le3m-4$. The hull codimension law S2980(2) needs no successor: it is [[S2842]](2) with $E=\Omega_T^\circ$ and $\mathcal I=(L\cup H)\setminus T$.

## Evidence

`attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 1.1, proof lines 105-107. R11 confirms the route theorem.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2980(1).
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1), which stands; re-pointed to S4090.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N31.md`): Correct. $\Omega_T^\circ\subseteq\Lambda_k$ gives $\lvert\Omega_T^\circ\rvert=h_{\Omega_T^\circ}(k)\le h_{F_*(T)}(k)$. S2620 on $F_*(T)$ gives the degree; S2621(1) gives the support split. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
