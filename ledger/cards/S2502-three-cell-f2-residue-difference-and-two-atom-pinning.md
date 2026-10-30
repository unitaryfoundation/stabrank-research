---
id: S2502
aliases: [S2502]
kind: theorem
title: "3-Cell Depth-Step Dichotomy and Two-Atom Pinning Theorem via F2-residue differences"
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S2100, S2120, S2122, S2500, S2501]
assumes: []
concludes: []
related: [S0925, S2124, S2126, S2201, S2503, S2505, S2506, S3808]
proofs: [attacks/round31-argon/11-loopy-hypergraph-01-depth.md]
referees: []
superseded_by: S3809
tags: [three-way-cell, depth-step-dichotomy, two-atom-pinning, phase-atom, f2-residue, round31]
statement_sha: 142d0d94106a9372
---

## Statement

Let $t = \sum_{l=1}^M c_l s_l \in R^{2^n}$ (in particular, any $0/1$ target $t \in \{0,1\}^{2^n}$), and let $T = \{i, j, k\} \in \mathcal{T}$ be any realised 3-cell ($\Omega_{\{i,j,k\}} \ne \emptyset$) with piece depths $e_i \ge e_j \ge e_k$ and $e_i \ge 1$ (so $e_i = e_j = e_T \ge e_k + 1$ by `S2500`). Let $\Theta_{ij}(T) := \{\tau_i(x)/\tau_j(x) : x \in \Omega_{\{i,j,k\}}\} \subseteq \mu_4$ be the set of phase ratios of $(i, j)$ realised on $\Omega_{\{i,j,k\}}$.

1. **(Two-Atom Pinning Bound: $|\Theta_{ij}(T)| \ge 2 \implies e_i = e_j \le \max(e_k, 0) + 2$):**
   Suppose $\Omega_{\{i,j,k\}}$ meets at least two distinct phase atoms $\zeta_1 \ne \zeta_2 \in \Theta_{ij}(T)$.
   - **(1a) General bound (any $e_k$):**
     $$e_i = e_j \le \max(e_k, 0) + v_\varpi(\zeta_1 - \zeta_2) \le \max(e_k, 0) + 2.$$
   - **(1b) Sharp bound when $e_k \ge 1$ ($\mathbb{F}_2$-residue difference law):**
     If $e_k \ge 1$, then $A_1 := c_i\zeta_1 + c_j$ and $A_2 := c_i\zeta_2 + c_j$ both have exact valuation $v_\varpi(A_1) = v_\varpi(A_2) = -e_k$, so $R/\varpi R \cong \mathbb{F}_2$ forces $v_\varpi(A_1 - A_2) \ge -e_k + 1$, giving
     $$e_i - e_k \le v_\varpi(\zeta_1 - \zeta_2) - 1 \le 1.$$
     Consequently, when $e_k \ge 1$ and $|\Theta_{ij}(T)| \ge 2$: $\Theta_{ij}(T) = \{\zeta_1, -\zeta_1\}$ has size $2$, the depth step is **at most $1$** ($e_i = e_j = e_k + 1$), and if $e_k \ge 2$ then $\tau_k/\tau_j$ must take two orthogonal values $\omega_1, \pm i\omega_1$ on $\Omega_{\{i,j,k\}}$ (which is impossible in any real-phase span).
2. **(Single-Atom Forcing under Depth Step $\ge 2$ or Gap $\ge 3$):**
   Whenever $e_i = e_j \ge \max(e_k, 0) + 3$, OR whenever $e_k \ge 1$ and $e_i = e_j \ge e_k + 2$ (as in every 2-adic halving step), OR whenever $e_i > e_k \ge 1$ in a real-phase span, one has $|\Theta_{ij}(T)| = 1$:
   $$\frac{\tau_i(x)}{\tau_j(x)} \equiv \zeta_{ij} \in \mu_4 \qquad \text{is constant on } \Omega_{\{i,j,k\}},$$
   and $-v_\varpi(c_i \zeta_{ij} + c_j) = e_k$ (if $e_k \ge 1$) or $c_i \zeta_{ij} + c_j \in R$ (if $e_k \le 0$).

## Description

Lemma 2.1 and Theorem 2.2 of `attacks/round31-argon/11-loopy-hypergraph-01-depth.md`. Establishes the fundamental 3-Cell Depth-Step Dichotomy: on any non-empty 3-cell $\Omega_{\{i,j,k\}}$ with $e_i = e_j > e_k$, either the depth drop from $\{i, j\}$ to $k$ is at most $2$ ($e_i = e_j \le \max(e_k, 0) + 2$, and in fact $\le e_k + 1$ if $e_k \ge 1$ and $\tau_i/\tau_j$ is non-constant), or else $\Omega_{\{i,j,k\}}$ is confined to a single phase atom $\tau_i(x)/\tau_j(x) \equiv \zeta_{ij}$ on which $\{i, j\}$ collapses to an effective single piece of depth $e_k$.

## Evidence

- `attacks/round31-argon/11-loopy-hypergraph-01-depth.md` §2.1 (Lemma 2.1, Theorem 2.2).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R04.md`, under this card.

## History

- 2026-10-22 created in round 31 by agent 11.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R04.md`): Wrong. Clause 2, third disjunct ($e_i>e_k\ge1$ real-phase) fails at $e_k=1$: $n=2$, $\chi_{10},1,\chi_{01}$ with $c=(\tfrac12,\tfrac i2,\tfrac{1-i}2)$. The route derives it only for $e_k\ge2$. All other clau
- 2026-10-30 attacks/round35-repair/W2-B-report.md: real-phase disjunct false at $e_k=1$, corrected to $e_k\ge2$ in S3809; clause 1 is true, S3808.
