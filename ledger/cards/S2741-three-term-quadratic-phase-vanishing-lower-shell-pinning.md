---
id: S2741
aliases: [S2741]
kind: theorem
title: "Exact classification of three-term Z4-quadratic phase vanishings and lower-shell pinning on downward k-subcubes for k = 3 and k = 5"
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N08.md]
priority: high
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-23
uses: [S2740]
related: [S2149, S2742, S2744, S2745, S2746]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, z4-quadratic-phase, 3-term-vanishing, lower-shell-pinning, downward-subcube, round31]
statement_sha: 28f160c2ac842e27
---

## Statement

Let $m \in \{1, 2, 3\}$ and let $c_1, \dots, c_m \in \mathbb{C}^\times$ be non-zero complex coefficients.
1. **(Classification of $\mu_4$ Solutions to $\sum_{j=1}^m c_j \zeta_j = 0$):** Let
   $$\mathcal{Z}(c_1, \dots, c_m) := \big\{(\omega_{1m}, \dots, \omega_{m-1, m}) \in \mu_4^{m-1} : c_1 \omega_{1m} + \dots + c_{m-1}\omega_{m-1, m} + c_m = 0\big\}.$$
   Then $|\mathcal{Z}(c_1)| = 0$, $|\mathcal{Z}(c_1, c_2)| \le 1$, and $|\mathcal{Z}(c_1, c_2, c_3)| \in \{0, 1, 2\}$. Moreover, $|\mathcal{Z}(c_1, c_2, c_3)| = 2$ if and only if, up to permuting $\{1, 2, 3\}$, there exist $\zeta_{12}, \zeta_{13} \in \mu_4$ and $s_0 \in \{\pm 1\}$ such that $c_2 = -\bar{\zeta}_{12} c_1$ and $c_3 = -(1 - s_0 i)\bar{\zeta}_{13} c_1$, in which case $c_1 \zeta_1 + c_2 \zeta_2 + c_3 \zeta_3 = 0$ holds if and only if there exists $s \in \{0, 1\}$ such that $\bar{\zeta}_{12}(\bar{\zeta}_1 \zeta_2) = i^{s_0 + 2s}$ and $\bar{\zeta}_{13}(\bar{\zeta}_1 \zeta_3) = i^{s_0 s}$.
2. **(Exact Lower-Shell Pinning on $Q_S^{\le 2}$ for all $k \ge 3$):** Let $k \ge 3$, let $Q_S \cong \mathbb{F}_2^k$ be a $k$-dimensional coordinate subcube, and let $g(y) = \sum_{j=1}^m c_j \tau_j(y)$ ($m \in \{1, 2, 3\}$, $c_j \in \mathbb{C}$) be a linear combination of $\mathbb{Z}_4$-quadratic phases $\tau_j(y) = i^{q_j(y)}$ on $Q_S$. If $g(y) = 0$ for all $y \in Q_S^{\le 2} := Q_S \cap (\Lambda_0 \cup \Lambda_1 \cup \Lambda_2)$, then
   $$g(y) = 0 \quad \text{for all } y \in Q_S \qquad (\text{in particular, } g(\mathbf{1}_S) = 0).$$
3. **(Origin-Free $\Lambda_1 \cup \Lambda_2$ Pinning at $k = 5$ and all $k \equiv 1, 2 \pmod 4$):** If $k \equiv 1 \text{ or } 2 \pmod 4$ (in particular $k = 5$) and $g(y) = \sum_{j=1}^m c_j \tau_j(y)$ ($m \in \{1, 2, 3\}$) vanishes on $Q_S^{(1,2)} := Q_S \cap (\Lambda_1 \cup \Lambda_2)$ (with no assumption at $y = 0$), then
   $$g(\mathbf{1}_S) = 0.$$

## Description

Proves that no 1-, 2-, or 3-term linear combination of full-support $\mathbb{Z}_4$-quadratic phases on a $k$-subcube $Q_S \cong \mathbb{F}_2^k$ ($k \ge 3$) can vanish on the weight-$\le 2$ shells $Q_S^{\le 2}$ without vanishing at the top vertex $\mathbf{1}_S \in \Lambda_k$ (and on all of $Q_S$). At $k = 5$, vanishing on just the $15$ weight-1 and weight-2 vertices $Q_S \cap (\Lambda_1 \cup \Lambda_2)$ already forces $g(\mathbf{1}_S) = 0$ without needing $g(0) = 0$.

## Evidence

Proved in `attacks/round31-argon/23-lower-weight-shells-pinning.md` Section 2 (Theorem 2.1) and verified in `scripts/r31_23_lower_shells_check.py`.

## History

- 2026-10-22 created in round 31 wave 2 by agent 23.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N08.md`): Minor. Route's branch $z'=-z$ is false ($c=(1,-(1-i),1)$ reaches it). The sealed classification still holds by a two-circles and cross-product repair; clauses 2 and 3 are correct. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: route 23 never invokes it; the proof invokes S2740 only (attacks/round36-referee/referee-N08.md).
- 2026-10-30 N08 uses correction: the proof invokes S2740 only; attacks/round36-referee/Z6-report.md.
