---
id: S2102
aliases: [S2102]
kind: theorem
title: truncated cell closure - restricting to intersections of at most mu deep pieces plus an exceptional set H_mu gives n-free dimension M + |H_mu| + mu binom(|W|, <= mu)
status: refuted
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0101, S0420, S0425, S0710, S0741, S0820, S0821, S2100, S2101]
related: [S1722, S1723, S1902, S1908, S1922, S1925, S2104, S2161, S2162, S2163, S2260, S2262, S2263, S4240]
proofs: [attacks/round30-structure/22-cell-closure.md]
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md]
superseded_by: S4240
tags: [lattice, cells, multiplicity, truncation, enlargement, integral-rank, round30]
statement_sha: 2d68235a31057f00
---

## Statement

Let $B=\{s_l=\tau_l\mathbf 1_{A_l}\}_{l\le M}$ be a family of unit-entry stabilizer states spanning $V\subseteq\mathbb Q(i)^{2^n}$ and let $\mu\ge0$ be an integer. Put $\mathcal I_{\le\mu}(B)=\{T\subseteq[M]:1\le|T|\le\mu,\ A_T\ne\emptyset\}$, $N_{\le\mu}(B)=|\mathcal I_{\le\mu}(B)|\le\sum_{j=1}^\mu\binom Mj$, $B^{\rm cell,\le\mu}=\{\tau_l\mathbf 1_{A_T}:T\in\mathcal I_{\le\mu}(B),\ l\in T\}$, $V^{\rm cell,\le\mu}=\mathrm{span}B^{\rm cell,\le\mu}$, $H_\mu(B)=\{x\in\mathbb F_2^n:|T(x)|>\mu\}$, and $\Delta(H_\mu(B))=\{\mathbf 1_{\{x\}}:x\in H_\mu(B)\}$. Let $\bar e(0)=\bar e(1)=0$, $\bar e(2)=2$, $\bar e(3)=3$, $\bar e(4)=4$, and $\bar e(\mu)=s(\mu)\le\lfloor\mu\log_2\mu\rfloor-\mu+2$ for $\mu\ge5$. Then:
(a) For $V^{\rm cell,\le\mu}_+=V^{\rm cell,\le\mu}+\mathrm{span}\Delta(H_\mu(B))$ we have $V\subseteq V^{\rm cell,\le\mu}_+$, $\dim V^{\rm cell,\le\mu}_+\le\mu N_{\le\mu}(B)+|H_\mu(B)|\le\mu\sum_{j=1}^\mu\binom Mj+|H_\mu(B)|$, and $r(V,V^{\rm cell,\le\mu}_+)\le e_\mu(V,B)\le\bar e(\mu)$, where $e_\mu(V,B)=\max\big(\max_{T\in\mathcal I_{\le\mu}(B)\ \text{non-flat}}\epsilon_T(V),\max_{T\in\mathcal I_{\le\mu}(B)\ \text{flat}}a_{\max}(V_T)\big)$.
(b) If $t\in R^{2^n}$ is integral and $t=\sum_{l\le M}b_ls_l$ ($b_l\in\mathbb Q(i)$) with deep web $W=\{l:v_\varpi(b_l)<0\}$ and $H_\mu(W)=\{x:\#\{l\in W:x\in A_l\}>\mu\}$, then there is a stabilizer-spanned $V'\ni t$ with $\varpi^{e_\mu(\mathrm{span}W,W)}t\in L_S(V')$ and
$$\dim V'\ \le\ (M-|W|)+|H_\mu(W)|+\mu N_{\le\mu}(W)\ \le\ M+|H_\mu(W)|+\mu\sum_{j=1}^\mu\binom{|W|}j,$$
so $\chi_R(\varpi^{\bar e(\mu)}t)\le M+|H_\mu(W)|+\mu\sum_{j=1}^\mu\binom{|W|}j$.

## Description

Truncates the Boolean Moebius inversion of [[S2100]]/[[S2101]] at intersections of size $|T|\le\mu$. At any point $x\notin H_\mu(B)$, $|T(x)|\le\mu$, so every subset $T\subseteq T(x)$ belongs to $\mathcal I_{\le\mu}(B)$ and the truncated Moebius sum $g_{\le\mu}\in L_{B^{\rm cell,\le\mu}}$ equals $\varpi^et_0(x)$ exactly; at $x\in H_\mu(B)$ the error $\varpi^et_0(x)-g_{\le\mu}(x)$ is integral and absorbed by the $|H_\mu(B)|$ point states $\Delta(H_\mu(B))$. Part (b) splits $t=t_{\rm sh}+t_W$ with $t_{\rm sh}\in L_{B\setminus W}$ and $t_W\in L_{\mathrm{span}W}$ as in [[S1723]](b) and [[S1922]].

Comparison with [[S1722]] and [[S1922]]: those cards expand atom indicators via Dickson ladders, paying $(4\lfloor n/2\rfloor+5)^\mu$ states per intersection $T$ to reach exponent $0$. Truncated cell closure uses no ladders and pays only $\mu$ states per intersection $T$ (completely $n$-free) at bounded exponent $\bar e(\mu)$, while still tolerating high-multiplicity exceptional sets such as the origin in Steiner packings ([[S1925]]) without the $2^M$ full cell blowup.

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 2.2 (Theorem 2.1) and Section 2.3 (Corollary 2.2).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N48.md`, under this card.

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.3): truncated Moebius sum g_{<= mu} outside H_mu(B) and shallow/deep split verified; unified with S2161-S2163 in S2260. Status set to refereed.
- 2026-10-30 round 36 flag, not chased: referees N02 and N03 report $\bar e(4)=4$ looks below the matrix ceiling 5 on punctured cells.
- 2026-10-30 round 36 flag, not chased: referee N41 builds $\epsilon_T(V)=5$ at $\mu=4$ by pulling an S0425 pattern back to $A\times\mathbb F_2$, so (a) and the last display of (b) lack a proof at $\mu=4$; S4196 uses only the first sentence of (b). See attacks/round36-referee/referee-N41.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N48.md`): Wrong. $e_\mu(V,B)\le\bar e(\mu)$ fails at $\mu=4$: a cutoff allows a non-flat $\lvert T\rvert=4$ cell with $\epsilon_T(V)=5$. Explicit 3-qubit family in Notes. |
- 2026-10-31 Refuted at $\mu=4$ by attacks/round36-referee/referee-N48.md: $e_4(V,B)\ge5$ on an explicit 3-qubit family; successor S4240; attacks/round36-referee/Y8-report.md.
