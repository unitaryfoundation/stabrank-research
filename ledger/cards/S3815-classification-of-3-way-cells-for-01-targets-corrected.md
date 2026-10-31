---
id: S3815
aliases: [S3815]
kind: theorem
title: classification of 3-way cells at depth at least 1 for 0/1 targets, with the degenerate coefficients of Regime II
status: refuted
priority: high
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0100, S2100, S2120, S2121, S2122, S2500, S2501, S3808, S3809]
assumes: []
concludes: []
related: [S2503, S2505, S2507, S2509, S2510]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md, attacks/round35-repair/W2-B-note.md#n3]
referees: []
superseded_by: S4191
tags: [three-way-cell, classification, phase-atom, round35]
lean:
statement_sha: 707003d283cf52bd
---

## Statement

Let $t=\sum_{l=1}^Mc_ls_l\in V\cap\{0,1\}^{2^n}$, let $T=\{i,j,k\}\in\mathcal T$ be realised with $e_i\ge e_j\ge e_k$ and $e_i\ge1$ (so $e_i=e_j>e_k$ by [[S2500]]), and let $\Theta_{ij}(T)$ be as in [[S3808]]. Then one of the following holds.

1. (Regime I: $|\Theta_{ij}(T)|=1$, $\rho_T=1$.) $\tau_i/\tau_j\equiv\zeta_{ij}$ and $\tau_k/\tau_j\equiv\zeta_{kj}$ are constant on $\Omega_T$, $t|_{\Omega_T}\equiv g\in\{0,1\}$, and $c_i\zeta_{ij}+c_j+c_k\zeta_{kj}=\eta\in\{0\}\cup\mu_4$, where $\eta=0$ if $g=0$, and $\eta=\tau_j|_{\Omega_T}^{-1}\in\mu_4$ with $\tau_i,\tau_j,\tau_k$ constant on $\Omega_T$ if $g=1$.
2. (Regime II: $|\Theta_{ij}(T)|=1$, $\rho_T=2$.) $\tau_i/\tau_j\equiv\zeta_{ij}$ is constant on $\Omega_T$ and $\tau_k/\tau_j$ is not. Then $c_k=0$ or $e_k\in\{0,1,2\}$; and $-v_\varpi(c_i\zeta_{ij}+c_j)=e_k$ whenever $c_i\zeta_{ij}+c_j\ne0\ne c_k$.
3. (Regime III: $e_k\ge1$, $\Theta_{ij}(T)=\{\zeta_1,-\zeta_1\}$, $e_i=e_j=e_k+1$.) $\Omega_T=S_+\sqcup S_-$ according to the value $\pm\zeta_1$. If $e_k\ge3$, then $\tau_k/\tau_j|_{S_+}\equiv\omega_+$, $\tau_k/\tau_j|_{S_-}\equiv\pm i\omega_+$, $\rho_T=2$, $t$ is constant on $S_+$ and on $S_-$, and with $\eta_\pm\in\{0\}\cup\mu_4$
$$c_j=\frac{\eta_++\eta_-}2-\frac{1\pm i}2c_k\omega_+,\qquad c_i\zeta_1=\frac{\eta_+-\eta_-}2-\frac{1\mp i}2c_k\omega_+.$$
4. (Regime IV: $|\Theta_{ij}(T)|\ge2$, $e_k\le0$.) $e_i=e_j\le2$.

In particular every realised 3-way cell with $e_k\ge3$ and $e_i=e_j\ge e_k+2$, and every realised 3-way cell with $e_k\ge3$ and real-valued $\tau_k/\tau_j$ on $\Omega_T$, lies in Regime I.

## Description

[[S2503]] with Regime II corrected, the only change. The sealed Regime II asserts $-v_\varpi(c_i\zeta_{ij}+c_j)=e_k\in\{0,1,2\}$ without assuming the two coefficients non-zero, as [[S2122]] does, and it fails at $c_i\zeta_{ij}+c_j=0$: $n=2$, $s_1=(-1)^{x_1}$, $s_2=(-1)^{x_1\oplus x_1x_2}$, $s_3=\mathbf 1_{x_2=0}$, $c=(-\frac12,\frac12,1)$, $T=\{1,2,3\}$ (note N3).

The rest of the proof is route 11, Theorem 2.3, with [[S3808]], [[S3809]] in place of [[S2502]]. The real-phase part of the last sentence uses [[S3809]](c), which needs only $e_k\ge2$; the depth-gap part uses [[S3809]](b). In both cases $e_k\ge3$ excludes Regime II by the note, and Regime III and IV by $|\Theta_{ij}(T)|=1$.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`, Section 2.2, Theorem 2.3 and proof.
- `attacks/round35-repair/W2-B-note.md`, N3.

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N29.md`, under this card.

## History

- 2026-10-30 created in round 35 by agent W2-B as the successor of S2503.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N29.md`): Wrong. Regime II fails: $n=2$, $s_1=(-1)^{x_1}$, $s_2=(-1)^{x_1+x_2}$, $s_3=\mathbf 1_{x_2=0}i^{x_1}$, $c=(\frac i2,\frac i2,1-i)$, $t=\mathbf 1_{x_2=0}$ has $e_k=-1$, $-v(\tilde c)=0$. Cause: S2122(2c) is false. |
- 2026-10-30 Referee N29: Regime II fails at depths $(2,2,-1)$, through S2122(2c). S4191 carries the true valuations. attacks/round36-referee/Y3-report.md.
