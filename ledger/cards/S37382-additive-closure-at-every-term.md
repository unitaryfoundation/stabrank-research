---
id: S37382
aliases: [S37382]
kind: theorem
title: additive closure at every term - in the frame where the centre is full-dimensional only the centre is needed, so the annulus (rho, rho + H_n] around every term is occupied whenever cd_u(B(u,rho)) <= pi_u - 2
status: refereed
priority: high
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37300, S36820, S35820, S36780, S37381, S36660]
assumes: []
concludes: []
related: [S37020, S37301, S37302, S37024, S37383, S37384, S37385]
proofs: [attacks/round56-milestone/04-many-centres.md]
referees: [attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md]
superseded_by:
tags: [W-state, product, Lagrangian-distance, closure, frame-change, uncertainty-principle, NORM-BASED, second-layer]
lean:
statement_sha: 2c20a58e72c7c4b9
---

## Statement

Let $B$ be a coordinate set, $\phi:\mathbb F_2^{N_q}\to\mathbb C$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $(T,c)$ a decomposition of $\phi$ by $K$ stabilizer states with all $c_w\ne0$ and no nonempty $N\subseteq T$ with $\sum_{w\in N}c_ww=0$. Notation of S36780 ($\delta$, $V_u$), $\pi_u=\dim\pi_B(V_u)$, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $\Lambda$ of S36660, $H_n=\lfloor\Lambda(K)+\log_2n\rfloor+1$, and $\mathrm{cd}_u$ as in S37381. Let $u\in T$, $\rho\ge0$ an integer, $N=B(u,\rho)$, $n=|N|$. If $\mathrm{cd}_u(N)\le\pi_u-2$ (for instance if $(n-1)(\rho+1)\le\pi_u-2$), then some $v\in T$ has $\rho<\delta(u,v)\le\rho+H_n$.

## Description

The deficit-free closure of line 02 (S37301) still re-centres at every member of the ball (ratio 6). In the frame of S37300, where $u$ has full support, the vanishing of $\sum_Nc_ww$ divided by $u$ on $A_u=\mathbb F_2^{N_q}$ is already a global zero-sum, so only the centre is used. There $e_w(u)=0$ for every term, hence $\delta(u,w)\le\sigma_w(u)\le\delta(u,w)+1$: near pieces have codimension $\le\rho+1$, far pieces $\ge\rho+H_n+1$, and Lemma Q (S36820) on the faces $\{x_a=x_b=1\}$, $a\ne b$ in the information set $B'$, kills the near sum on $Y_{B'}$; it is invariant under $J=\bigcap_NI_w(u)$, which in the full frame equals the $X$-parts of $G_N(u)$ (codimension exactly $\mathrm{cd}_u(N)$), and the budget extends the vanishing to all of $\mathbb F_2^{N_q}$. All three costs of the ratio 6 (re-centring, deficit, doubled near codimension) disappear: the law is additive. Corollary (linear growth): if $s(sH_s+1)+2\le\pi_u$ then $|B(u,sH_s)|\ge s+1$ and a block Pauli fixes $u$ and $s$ further terms; this alone gives $\epsilon<\frac17$ in S37025's formula. NORM-BASED through Lemma Q and S2303(2); depends on S37300 (unrefereed when written).

## Evidence

`attacks/round56-milestone/04-many-centres.md`, Section 1.3 (Theorem AC, Corollary AC').

## History

- 2026-11-23 created in round 56 by line 04 (many centres).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md (fixes listed there).
