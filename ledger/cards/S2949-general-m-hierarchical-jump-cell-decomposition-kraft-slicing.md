---
id: S2949
aliases: [S2949]
slug: general-m-hierarchical-jump-cell-decomposition-kraft-slicing
kind: theorem
title: General-m hierarchical jump-cell decomposition and Kraft subcriticality across levels 2 to mu0
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0052, S0065, S2140, S2343, S2345, S2803, S2805, S2940, S2941, S2947, S3845, S3846]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: []
tags: [hierarchical-absorption, jump-cells, kraft-subcriticality, general-mu0, layer-slicing, round31, wave3]
superseded_by: S3846
statement_sha: 318f07268a966a85
---

## Statement

In the setting of `S2942` with $\mu_0 \in \{3, \dots, 8\}$ and cutoff $T_*(\mu_0)$, fix a non-increasing sequence of dimension thresholds
$$d_2^* \ge d_3^* \ge \dots \ge d_{\mu_0 - 1}^* \ge d_{\mu_0}^* := T_*(\mu_0)$$
with step gaps $c_j^* := d_j^* - d_{j+1}^* - 1 \ge 1$ ($2 \le j \le \mu_0 - 1$). Then:

1. (**Hierarchical absorption vs. codimension-jump partition of $\bigcup_{m=3}^{\mu_0} \mathrm{Ov}_m^{\mathrm{lo}}$**) Every realized low-dimension parity hull $F_*(T,a)$ ($3 \le |T| = m \le \mu_0$, $\Omega_{T,a}^\circ \ne \emptyset$, $\dim F_*(T,a) \le T_*(\mu_0)$) satisfies one of:
   - (**Low-ancestor absorption at level $j \in \{2, \dots, m-1\}$**) There exists a subset $S \subset T$ of size $|S| = j \in \{2, \dots, m-1\}$ with $\dim A_S \le d_j^*$, in which case $\Omega_{T,a}^\circ \subseteq F_*(T,a) \subseteq A_T \subseteq A_S$ is absorbed into the family $\mathcal{P}_{j, \mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_j^*)$ of inclusion-maximal low $j$-wise intersection flats of dimension $\le d_j^*$; or
   - (**Pure codimension-jump $m$-cell**) Every proper subset $S \subset T$ of size $j \in \{2, \dots, m-1\}$ has $\dim A_S > d_j^*$, while $\dim F_*(T,a) \le T_*(\mu_0) = d_{\mu_0}^*$. Denoting by $\mathcal{T}_{m, \mathrm{jump}}^{\max}(H_{\mathrm{deep}}, \mathbf{d}^*)$ the family of inclusion-maximal parity hulls $F_*(T,a)$ of pure codimension-jump $m$-cells, we have unconditionally:
     $$\binom{n}{k} \le |L| D_k\big(T_*(\mu_0)\big) + \sum_{j=2}^{\mu_0 - 1} \big|\mathcal{P}_{j, \mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_j^*)\big| D_k(d_j^*) + \sum_{m=3}^{\mu_0} \big|\mathcal{T}_{m, \mathrm{jump}}^{\max}(H_{\mathrm{deep}}, \mathbf{d}^*)\big| D_k\big(T_*(\mu_0)\big) + h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k).$$

2. (**Kraft subcriticality of jump $m$-cells inside any high $(m-1)$-flat $A_{T_{m-1}}$**) For any $(m-1)$-tuple $T_{m-1} \in \binom{H_{\mathrm{deep}}}{m-1}$ with $\dim A_{T_{m-1}} > d_{m-1}^*$, every low-dimension $m$-cell parity hull $F_*(T_{m-1} \cup \{l_m\}, a)$ ($\dim \le T_*(\mu_0)$) has codimension $\ge d_{m-1}^* + 1 - T_*(\mu_0)$ in $A_{T_{m-1}}$, so the union of all such low-dimension $m$-cell hulls inside $A_{T_{m-1}}$ has Kraft density at most $2^{m-1} M_{\mathrm{deep}} 2^{-(d_{m-1}^* + 1 - T_*(\mu_0))}$.

## Description

Generalizes the hybrid pair/triple decomposition of `S2803` and `S2805` to all cell levels $2 \le j \le \mu_0$ ($\mu_0 \le 8$). Any low-dimension $m$-cell that contains a low-dimension $j$-subset ($j < m$) is absorbed into the single $j$-wise intersection flat $A_S$, while any remaining low-dimension $m$-cell must experience a large codimension jump from its $(m-1)$-subsets and is Kraft-subcritical inside every high $(m-1)$-flat.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 5, Theorem 5.3).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R08.md`): Overclaimed. (2) and the dichotomy hold; the inequality in (1) rests on S2942(2) and is unproved for $\mu_0\in\{7,8\}$ outside the regime, despite "unconditionally". Proved for $\mu_0\le6$. |
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Overclaimed; same range fix as S3840, unpaired becomes not zero-residual, clause 2 is S3845; sealed unconditionally unproved at $\mu_0=7,8$.
