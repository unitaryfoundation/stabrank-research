---
id: S4240
aliases: [S4240]
kind: theorem
title: truncated cell closure with exponent 5 at mu = 4 - intersections of at most mu deep pieces plus H_mu give n-free dimension M + |H_mu| + mu binom(|W|, <= mu)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0100, S0101, S0420, S0425, S0710, S0741, S0820, S0821, S2100, S2101]
assumes: []
concludes: []
related: [S2102, S1722, S1723, S1902, S1908, S1922, S1925, S2162, S2163, S4196]
proofs: [attacks/round30-structure/22-cell-closure.md, attacks/round36-referee/referee-N48.md, attacks/round36-referee/referee-N43.md]
referees: [attacks/round36-referee/referee-N115.md]
superseded_by:
tags: [lattice, cells, multiplicity, truncation, enlargement, integral-rank, successor]
lean:
statement_sha: 155ca645096cc3d1
---

## Statement

With the notation of [[S2100]] and [[S2101]], let $B=\{s_l=\tau_l\mathbf 1_{A_l}\}_{l\le M}$ be a family of unit-entry stabilizer states spanning $V\subseteq\mathbb Q(i)^{2^n}$ and let $\mu\ge0$ be an integer. Put $\mathcal I_{\le\mu}(B)=\{T\subseteq[M]:1\le|T|\le\mu,\ A_T\ne\emptyset\}$, $N_{\le\mu}(B)=|\mathcal I_{\le\mu}(B)|\le\sum_{j=1}^\mu\binom Mj$, $B^{\rm cell,\le\mu}=\{\tau_l\mathbf 1_{A_T}:T\in\mathcal I_{\le\mu}(B),\ l\in T\}$, $V^{\rm cell,\le\mu}=\mathrm{span}B^{\rm cell,\le\mu}$, $H_\mu(B)=\{x\in\mathbb F_2^n:|T(x)|>\mu\}$, $\Delta(H_\mu(B))=\{\mathbf 1_{\{x\}}:x\in H_\mu(B)\}$, and $e_\mu(V,B)=\max\big(\max_{T\in\mathcal I_{\le\mu}(B)\ \text{non-flat}}\epsilon_T(V),\max_{T\in\mathcal I_{\le\mu}(B)\ \text{flat}}a_{\max}(V_T)\big)$, over realised $T$, the empty maximum being $0$. Let $\bar e(0)=\bar e(1)=0$, $\bar e(2)=2$, $\bar e(3)=3$, $\bar e(4)=4$, $\bar e(\mu)=s(\mu)\le\lfloor\mu\log_2\mu\rfloor-\mu+2$ for $\mu\ge5$, and let $e_*(\mu)=\bar e(\mu)$ for $\mu\ne4$, $e_*(4)=5$. Call $(B,\mu)$ *clean* if $\mu\ne4$, or if $\mu=4$ and no realised non-flat $T\in\mathcal I_{\le4}(B)$ has $|T|=4$ (for instance $H_4(B)=\emptyset$). Then:
(a) For $V^{\rm cell,\le\mu}_+=V^{\rm cell,\le\mu}+\mathrm{span}\Delta(H_\mu(B))$ we have $V\subseteq V^{\rm cell,\le\mu}_+$, $\dim V^{\rm cell,\le\mu}_+\le\mu N_{\le\mu}(B)+|H_\mu(B)|\le\mu\sum_{j=1}^\mu\binom Mj+|H_\mu(B)|$, and $r(V,V^{\rm cell,\le\mu}_+)\le e_\mu(V,B)\le e_*(\mu)$, with $e_\mu(V,B)\le\bar e(\mu)$ when $(B,\mu)$ is clean.
(b) If $t\in R^{2^n}$ is integral and $t=\sum_{l\le M}b_ls_l$ ($b_l\in\mathbb Q(i)$) with deep web $W=\{l:v_\varpi(b_l)<0\}$ and $H_\mu(W)=\{x:\#\{l\in W:x\in A_l\}>\mu\}$, then there is a stabilizer-spanned $V'\ni t$ with $\varpi^{e_\mu(\mathrm{span}W,W)}t\in L_S(V')$ and
$$\dim V'\ \le\ (M-|W|)+|H_\mu(W)|+\mu N_{\le\mu}(W)\ \le\ M+|H_\mu(W)|+\mu\sum_{j=1}^\mu\binom{|W|}j,$$
so $\chi_R(\varpi^{e_*(\mu)}t)\le M+|H_\mu(W)|+\mu\sum_{j=1}^\mu\binom{|W|}j$, and the same with $\bar e(\mu)$ in place of $e_*(\mu)$ when $(W,\mu)$ is clean.

## Description

Successor of [[S2102]], refuted by referee N48.

What was wrong. S2102 sealed $e_\mu(V,B)\le\bar e(\mu)$ for every $\mu$. Route 22 takes $\bar e(4)=4$ from its Corollary 1.7, where "non-flat implies $|T|\le\mu-1$" uses the true multiplicity, while $\mu$ here is a cutoff. A cell with $|T|=4$ can be non-flat, and then only $s(4)=5$ is available. Counterexample, $n=3$, $\mu=4$: $s_l=g_l(x,y)$ for $l\le4$ with the family $G$ of `attacks/round36-referee/referee-N48.md`, and $s_5=\mathbf 1_{\{w=0\}}$. Then $T=\{1,2,3,4\}$ has $\Omega_T=\{w=1\}$ and $\epsilon_T(V)\ge5$.

What changed. The bound is $e_*(\mu)$, which differs from $\bar e(\mu)$ at $\mu=4$ only. The sealed $\bar e(4)=4$ is kept under "clean", which [[S2110]](c) uses at true multiplicity. $\bar e$ stays defined here because [[S2105]] reads its values. The first sentence of (b) and the dimension displays are the root's. Whether $r(V,V^{\rm cell,\le4}_+)\le4$ and $\chi_R(\varpi^4t)\le\dots$ hold in general at $\mu=4$ is open: in the example $r=0$, and only the middle link fails.

Proof. Up to $r\le e_\mu$ this is route 22 Theorem 2.1 and Corollary 2.2: Moebius truncation at $|T|\le\mu$, flat cells disjoint from $H_\mu$, and the discrepancy in $L_{\Delta(H_\mu)}$, all checked in N48. Bound on $e_\mu$: for realised $T$ with $|T|\le\mu$, both $\epsilon_T(V)$ and $a_{\max}(V_T)$ are at most $s(\rho_T)$ ([[S2100]](ii), [[S0420]]), with $s(1)=0$, $s(2)=2$, $s(3)\le3$, $s(4)=5$, and $s$ non-decreasing by bordering (`attacks/round36-referee/referee-N43.md`, note on S4196). This gives $e_*(\mu)$. In the clean case at $\mu=4$, non-flat cells have $|T|\le3$, and flat cells have $a_{\max}(V_T)\le4$ by [[S0425]]. The last display of (b) follows with [[S0101]], [[S0821]].

## Evidence

- `attacks/round30-structure/22-cell-closure.md`, Section 2.2 (Theorem 2.1) and Section 2.3 (Corollary 2.2).
- `attacks/round36-referee/referee-N48.md`, family $G$ and the notes on S2102.
- `attacks/round36-referee/referee-N43.md`, note on S4196, for the monotonicity of $s$.

## History

- 2026-10-31 created in round 36 by agent Y8 as successor of S2102.
- 2026-10-31 Created as successor of S2102: exponent 5 at $\mu=4$, sealed 4 kept when no non-flat $|T|=4$ cell is realised; attacks/round36-referee/Y8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N115.md`): Correct. Route 22 Theorem 2.1 and Corollary 2.2 re-derived; $e_\mu\le e_*(\mu)$ from S2100(ii), S0420, bordering; clean case from S0425; $\chi_R$ via S0101. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
