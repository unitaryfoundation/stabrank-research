---
id: S4191
aliases: [S4191]
kind: theorem
title: classification of 3-way cells at depth at least 1 for 0/1 targets with the true Regime II valuations
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0100, S2120, S2500, S3808, S3809, S4190]
assumes: []
concludes: []
related: [S3815, S2503, S2505, S2507, S2509, S2510]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md, attacks/round36-referee/referee-N29.md, attacks/round36-referee/Y3-note.md#n1]
referees: [attacks/round37-referee/referee-R19.md]
superseded_by:
tags: [three-way-cell, classification, phase-atom, round36]
lean:
statement_sha: 7eec41ea88bccb62
---

## Statement

Let $t=\sum_{l=1}^Mc_ls_l\in V\cap\{0,1\}^{2^n}$, let $T=\{i,j,k\}\in\mathcal T$ be realised with $e_i\ge e_j\ge e_k$ and $e_i\ge1$ (so $e_i=e_j>e_k$ by [[S2500]]), and let $\Theta_{ij}(T)$ be as in [[S3808]]. Then one of the following holds.

1. (Regime I: $|\Theta_{ij}(T)|=1$, $\rho_T=1$.) $\tau_i/\tau_j\equiv\zeta_{ij}$ and $\tau_k/\tau_j\equiv\zeta_{kj}$ are constant on $\Omega_T$, $t|_{\Omega_T}\equiv g\in\{0,1\}$, and $c_i\zeta_{ij}+c_j+c_k\zeta_{kj}=\eta\in\{0\}\cup\mu_4$, where $\eta=0$ if $g=0$, and $\eta=\tau_j|_{\Omega_T}^{-1}\in\mu_4$ with $\tau_i,\tau_j,\tau_k$ constant on $\Omega_T$ if $g=1$.
2. (Regime II: $|\Theta_{ij}(T)|=1$, $\rho_T=2$.) $\tau_i/\tau_j\equiv\zeta_{ij}$ is constant on $\Omega_T$ and $\tau_k/\tau_j$ is not. Put $\tilde c=c_i\zeta_{ij}+c_j$. Then $c_k=0$ or $e_k\in\{-1,0,1,2\}$. If $\tilde c\ne0\ne c_k$, then $(-v_\varpi(\tilde c),e_k)\in\{(2,2),(1,1),(0,-1),(-1,0)\}$. If $\tilde c=0\ne c_k$, then $c_k\in\mu_4$, $e_k=0$, $t\equiv1$ on $\Omega_T$ and $\tau_k$ is constant on $\Omega_T$. In particular, if $e_k\ge1$ then $-v_\varpi(\tilde c)=e_k\in\{1,2\}$, and if $e_k\le0$ then $\tilde c\in R$.
3. (Regime III: $e_k\ge1$, $\Theta_{ij}(T)=\{\zeta_1,-\zeta_1\}$, $e_i=e_j=e_k+1$.) $\Omega_T=S_+\sqcup S_-$ according to the value $\pm\zeta_1$. If $e_k\ge3$, then $\tau_k/\tau_j|_{S_+}\equiv\omega_+$, $\tau_k/\tau_j|_{S_-}\equiv\pm i\omega_+$, $\rho_T=2$, $t$ is constant on $S_+$ and on $S_-$, and with $\eta_\pm\in\{0\}\cup\mu_4$
$$c_j=\frac{\eta_++\eta_-}2-\frac{1\pm i}2c_k\omega_+,\qquad c_i\zeta_1=\frac{\eta_+-\eta_-}2-\frac{1\mp i}2c_k\omega_+.$$
4. (Regime IV: $|\Theta_{ij}(T)|\ge2$, $e_k\le0$.) $e_i=e_j\le2$.

In particular every realised 3-way cell with $e_k\ge3$ and $e_i=e_j\ge e_k+2$, and every realised 3-way cell with $e_k\ge3$ and real-valued $\tau_k/\tau_j$ on $\Omega_T$, lies in Regime I.

## Description

Successor of [[S3815]], refuted by referee N29; Regimes I, III, IV and the last sentence are unchanged. Only Regime II changes. Sealed Regime II said $e_k\in\{0,1,2\}$ and $-v_\varpi(\tilde c)=e_k$ when $\tilde c\ne0\ne c_k$, by the false tie of [[S2122]](2c). Counterexample: $n=2$, $s_1=(-1)^{x_1}$, $s_2=(-1)^{x_1+x_2}$, $s_3=\mathbf 1_{x_2=0}i^{x_1}$, $c=(\frac i2,\frac i2,1-i)$, $t=\mathbf 1_{x_2=0}$, depths $(2,2,-1)$, $\tilde c=i$.

Proof. The split is exhaustive: $|\Theta_{ij}(T)|=1$ gives I or II according to $\rho_T$, and $|\Theta_{ij}(T)|\ge2$ gives III or IV by [[S3808]](2), (1). Regime I: $t=\eta\tau_j$ on $\Omega_T$. Regime II: apply [[S4190]] to $\tilde c\tau_j+c_k\tau_k$ on $\Omega_T$ when both coefficients are non-zero; if $\tilde c=0\ne c_k$, then $c_k\tau_k=t$ is nowhere zero. Regime III: for $x,x'\in S_\pm$, $c_k(\omega(x)-\omega(x'))\in R$ forces $\omega$ constant at $e_k\ge3$, [[S3808]](3) gives $\omega_-=\pm i\omega_+$, and $\eta_\pm=\pm c_i\zeta_1+c_j+c_k\omega_\pm$. Last sentence: [[S3809]](b) or (c) gives $|\Theta_{ij}(T)|=1$; if $\omega=\tau_k/\tau_j$ took values $\omega_1\ne\omega_2$, the values $u_r=\tilde c+c_k\omega_r\in\{0\}\cup\mu_4$ would give $v_\varpi(c_k)=v_\varpi(u_1-u_2)-v_\varpi(\omega_1-\omega_2)\ge-2$, against $e_k\ge3$.

Against S3815's `uses`: [[S0001]], [[S2100]] were never invoked; [[S2121]] does not apply, since $S_\pm$ and the set in Regime II are not private cells, and the step is one line; [[S2122]] gives way to [[S4190]]; [[S2501]] is no longer needed.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`, Section 2.2.
- `attacks/round36-referee/referee-N29.md`, S3815: counterexamples E1, E2, the true list, Regime III, the last sentence.
- `attacks/round36-referee/Y3-note.md`, N1.

## History

- 2026-10-30 created in round 36 by agent Y3 as the successor of S3815.
- 2026-10-30 Created by Y3 as the successor of S3815. attacks/round36-referee/Y3-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R19.md`): Correct. All four regimes, the split and the last sentence re-derived, including both Regime III formulas with signs and the Regime II valuation list, also directly from the two-value equations. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
