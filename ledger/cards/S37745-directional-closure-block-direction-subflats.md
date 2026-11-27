---
id: S37745
aliases: [S37745]
kind: theorem
title: directional closure - random subflats in block directions; in every local annulus some term is near-invariant or locally linear along the block, and shared factors are at local distance zero (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S2303, S35820, S36660, S36820, S37300, S37382]
assumes: []
concludes: []
related: [S37743, S37744, S37746]
proofs: [attacks/round57-layer-three/03-local-uncertainty.md]
referees: [attacks/round57-layer-three/07-referee-03.md]
superseded_by:
tags: [uncertainty, closure, NORM-BASED, third-layer, product]
lean:
statement_sha: d492d1f72e32853f
---

## Statement

(a) Let $W$ be a flat, $E\le V_W$ of dimension $D_E$, $f=\sum_{i=0}^rh_i$ on $W$ with $h_i$ invariant under $L_i\le V_W$, $\mathrm{codim}_E(L_i\cap E)\le\tau$, and $g_j=\psi_j\mathbf 1_{P_j}$ ($j\le N$) stabilizer pieces with forms $\beta_j$ and $\dim\mathrm{rad}(\beta_j|_{V_{P_j}\cap E})\le D_E-\tau-G'$. If $f+\sum_jc_jg_j\equiv0$ on $W$ and $G'>\Lambda(N)-5+\log_2(r+1)$ ($\Lambda$ of [[S36660]]), then $f\equiv0$ on $W$.
(b) In the setting of Theorem AC ([[S37382]]) after a frame change by a Clifford acting outside a coordinate set $B$ with $|B|=\pi_u$ and $A_{gu}=\mathbb F_2^{N_q}$ (as [[S37300]]), put $\delta_B(w)=\mathrm{codim}_{\mathbb F_2^B}(I_w(u)\cap\mathbb F_2^B)$ and $\ell_B(w)=\pi_u-\dim\mathrm{rad}(\beta_w|_{V_w\cap\mathbb F_2^B})$, $\beta_w$ the form of $w/u$ on $A_w$. Let $\rho\ge0$, $N=\{w:\delta_B(w)\le\rho\}$, $n=|N|$, $J_B=\bigcap_{w\in N}I_w(u)\cap\mathbb F_2^B$. If $\mathrm{codim}_{\mathbb F_2^B}J_B\le\pi_u-2$, some $w\in T$ has $\delta_B(w)>\rho$ and $\ell_B(w)<\rho+\lfloor\Lambda(K)+\log_2n\rfloor+1$; and each $v\in J_B$ is the $X$-part of a Pauli in $\mathrm{Stab}(u)$ fixing every element of $N$.

## Description

Lemma Q with the random subspace drawn inside a fixed direction space $E$ (here: block directions on a face); near/far are measured along $E$ only. Always $\ell_B\le\delta_B\le\sigma_w(u)$. Gain: if $u=\alpha\otimes\beta$ across $A|\bar A$ ($B\subseteq A$, product frame), every $\alpha\otimes\beta'$ has $\delta_B=0$, so factor sharing, invisible to the $\delta$-closure, is a local cluster at radius $0$ fixed by one block Pauli. Cost: a new obstruction, *locally linear* terms ($\ell_B$ small, $\delta_B$ large, e.g. $w/u=(-1)^{x_B\cdot My}$), which are characters on every $B$-coset; and the joint cost is a star ($\sum\delta_B$), not a spanning tree, since $\delta_B$ is centred. The threshold is still $\Lambda(K)$.

## Evidence

`attacks/round57-layer-three/03-local-uncertainty.md` §1.5 (Lemma QE, Theorem ACE, gains and costs).

## History

- 2026-11-23 created in round 57 by line 03.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
