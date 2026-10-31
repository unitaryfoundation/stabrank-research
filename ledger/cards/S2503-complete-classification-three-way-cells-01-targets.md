---
id: S2503
aliases: [S2503]
kind: theorem
title: "Complete classification of 3-way overlap cells for 0/1 targets at depth >= 1"
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S2100, S2120, S2121, S2122, S2500, S2501, S3808, S3809]
assumes: []
concludes: []
related: [S0925, S2123, S2124, S2126, S2201, S2505]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: []
superseded_by: S4191
tags: [three-way-cell, cell-classification, zero-one-target, local-rank, valuation-pinning, round31]
statement_sha: cf908900601ef0ce
---

## Statement

Let $t = \sum_{l=1}^M c_l s_l \in V \cap \{0,1\}^{2^n}$ be a $0/1$ target, and let $T = \{i, j, k\} \in \mathcal{T}$ be a realised 3-way cell ($\Omega_T \ne \emptyset$) with piece depths $e_i \ge e_j \ge e_k$ and $e_i \ge 1$ (so $e_i = e_j > e_k$ by `S2500`). Let $\Theta_{ij}(T) = \{\tau_i(x)/\tau_j(x) : x \in \Omega_T\}$. Then $\Omega_T$ falls into one of four regimes:

1. **(Regime I — Single-Atom Rank-1 3-Cell: $|\Theta_{ij}(T)| = 1$ and $\rho_T = 1$):**
   Both $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ and $\tau_k(x)/\tau_j(x) \equiv \zeta_{kj} \in \mu_4$ are constant on $\Omega_T$, the target $t|_{\Omega_T} \equiv g_{ijk} \in \{0,1\}$ is constant on $\Omega_T$, and
   $$c_i \zeta_{ij} + c_j + c_k \zeta_{kj} = \eta_{ijk} \in \{0\} \cup \mu_4$$
   ($\eta_{ijk} = 0$ if $g_{ijk} = 0$; $\eta_{ijk} = \tau_j|_{\Omega_T}^{-1} \in \mu_4$ with $\tau_i, \tau_j, \tau_k$ constant on $\Omega_T$ if $g_{ijk} = 1$).
2. **(Regime II — Single-Atom Rank-2 Effective-2-Cell: $|\Theta_{ij}(T)| = 1$ and $\rho_T = 2$):**
   Here $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij} \in \mu_4$ is constant on $\Omega_T$ while $\tau_k/\tau_j$ takes $\ge 2$ values on $\Omega_T$. Applying `S2122`(2) to $(c_i\zeta_{ij} + c_j)\tau_j + c_k\tau_k = t|_{\Omega_T}$ pins the third piece $k$ at depth $\le 2$:
   $$-v_\varpi(c_i \zeta_{ij} + c_j) = e_k \in \{0, 1, 2\}.$$
3. **(Regime III — Two-Atom Gaussian-Split 3-Cell at $e_k \ge 1$: $|\Theta_{ij}(T)| = 2$ and $e_i = e_j = e_k + 1$):**
   Here $\Theta_{ij}(T) = \{\zeta_1, -\zeta_1\}$ splits $\Omega_T = S_+ \sqcup S_-$. If $e_k \ge 3$, then $\tau_k/\tau_j|_{S_+} \equiv \omega_+$ and $\tau_k/\tau_j|_{S_-} \equiv \pm i \omega_+$ are orthogonal constants, $\rho_T = 2$, $t$ is constant on $S_+$ and on $S_-$, and
   $$c_j = \frac{\eta_+ + \eta_-}{2} - \frac{1 \pm i}{2} c_k \omega_+, \qquad c_i \zeta_1 = \frac{\eta_+ - \eta_-}{2} - \frac{1 \mp i}{2} c_k \omega_+ \qquad (\eta_\pm \in \{0\} \cup \mu_4).$$
4. **(Regime IV — Shallow Pinning Regime: $|\Theta_{ij}(T)| \ge 2$ and $e_k \le 0$):**
   Here $e_k \le 0$ ($c_k \in R$) and $e_i = e_j \le 2$.

In particular, **every realised 3-way cell $\Omega_{\{i,j,k\}}$ with $e_k \ge 3$ and $e_i = e_j \ge e_k + 2$ (and every realised 3-way cell with $e_k \ge 3$ in a real-phase span) lies in Regime I ($\rho_T = 1$, $t|_{\Omega_T}$ constant)**.

## Description

Theorem 2.3 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Extends the 1-way (`S2121`) and 2-way (`S2122`) cell classifications for $0/1$ targets to all 3-way overlap cells $\Omega_{\{i,j,k\}}$ at depth $\ge 1$ by combining `S2500`–`S2502` with `S2122`. Shows that above $e_k = 2$, no 3-cell can have $\rho_T = 3$, and any 2-adic halving step ($e_i = e_j = e_k + 2$ with $e_k \ge 3$) forces $\rho_T = 1$ and constant target value $t|_{\Omega_T} \in \{0,1\}$.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §2.2 (Theorem 2.3).

Refuted in round 35: the counterexample is in `attacks/round35-repair/W2-B-report.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: Regime II fails at $c_i\zeta_{ij}+c_j=0$ (note N3), on its own account, not from S2502; everything else true, S3815.
