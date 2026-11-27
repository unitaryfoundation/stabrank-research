---
id: S3003
slug: high-leader-pair-ov4-density-dichotomy
title: High-dimension leader-pair closure-gap elimination and 4-overlap density forcing on delta in {1, 2, >=3}
kind: theorem
status: refuted
priority: high
tags: [Dicke, fixed-k, leader-pair, 4-overlap, kraft-inequality, round31]
uses: [S0001, S0047, S0052, S0100, S2240, S2242, S2341, S2403, S2480, S2644, S2681, S2803, S2804, S3000, S3001, S3002]
related: [S0023, S0045, S0351, S0622, S2805]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3874
statement_sha: 7801292bab8e79b4
---

## Statement

Let $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ be a high-dimension leader pair with $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$, $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$, and $d_{12} := \dim A_{12} > d_2^* := T_* + \lceil\log_2 M_{\mathrm{deep}}\rceil + 6$ (with $d_{12} \ge T_* + \lceil\log_2(16|L| + 1)\rceil$). Then:
1. **(Unconditional Elimination of Ambient-High Triples and Subcriticality of Surviving 3-Cells):** Every $l_3 \in \mathcal{T}_3^{\mathrm{amb\text{-}hi}}(l_1, l_2)$ ($\dim A_{\{l_1,l_2,l_3\}, a} > T_*$) is unconditionally eliminated at zero closure cost by `S3000`, removing the affine-fullness hypothesis of `S2803(2)(a)`, and the union of all surviving ambient-low 3-cells on $A_{12}$ has size at most $2 M_{\mathrm{deep}} 2^{T_*} \le 2^{-6}|A_{12}|$.
2. **(Unconditional $\delta = 1$ Odd-Parity Hyperplane Dichotomy):** When $(\lambda_{l_1} - \lambda_{l_2})|_{A_{12}} \not\equiv 0 \pmod 2$, at least $\frac{27}{32}|H_{12}^{\mathrm{odd}}| = \frac{27}{64}|A_{12}|$ points of $H_{12}^{\mathrm{odd}}$ lie in zero-cost eliminated ambient-high subflats ($\dim A_{\{l_1,l_2,l_3\}, a} > T_*$, $l_3 \in H_{=e_1-1}$) or in $\mathrm{Ov}_4(H_{\mathrm{deep}})$.
3. **(Unconditional $\delta = 2$ and $\delta \ge 3$ Even-Parity Phase-Atom Dichotomies):** On $Q_{12}(-\zeta_{12})$ (when non-empty and non-constant on $H_{12}^{\mathrm{even}}$, $\delta = 2$) and on $Q_{12}(\zeta_{12})$ (when non-empty and $e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{sh}} + 1$, $\delta \ge 3$), at least $\frac{5}{64}|A_{12}|$ points lie in zero-cost eliminated ambient-high subflats $A_{\{l_1,l_2,l_3\}, a_{13}}$ ($\dim > T_*$) or in $\mathrm{Ov}_4(H_{\mathrm{deep}})$.

## Proof Summary

By `S3000`, every ambient-high subflat $A_{\{l_1,l_2,l_3\}, a}$ ($\dim > T_*$) is eliminated at zero closure cost without requiring $\dim F_*(T,a) > T_*$. Since at most $2 M_{\mathrm{deep}}$ ambient-low subflats of size $\le 2^{T_*}$ exist on $A_{12}$, they cover at most $2^{-6}|A_{12}|$ points, so the phase-atom covering identities of `S2403`, `S2804`, and `S3001` force the remaining mass of $H_{12}^{\mathrm{odd}}$, $Q_{12}(-\zeta_{12})$, and $Q_{12}(\zeta_{12})$ into ambient-high subflats or $\mathrm{Ov}_4(H_{\mathrm{deep}})$. See Theorem 5.1 of `attacks/round31-argon/36-leader-pair-absorption-k3-k5.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R11.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Wrong. Clause 3's $\frac5{64}$ needs $\lvert U\cap A_{12}\rvert\le\frac1{32}\lvert A_{12}\rvert$; the hypotheses give $\frac1{16}$, hence $\frac3{64}$. A padded gadget stays below $\frac5{64}$. Clauses 1, 2 
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Wrong; $\frac5{64}$ becomes $\frac3{64}$; S3874 merges the three clauses in one count and does not use S2803, S2804.
