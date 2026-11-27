---
id: S3005
slug: master-leader-pair-absorption-k3-k5-k7
title: Master fixed-k layer slicing theorem at k = 3, 5, 7 with ambient-high 3-cell elimination and leader-pair hub absorption
kind: theorem
status: deprecated
priority: high
tags: [Dicke, fixed-k, k-equals-3, k-equals-5, k-equals-7, master-slicing, round31]
uses: [S0001, S0047, S0052, S0100, S0420, S0623, S2240, S2260, S2343, S2345, S2346, S2682, S2802, S2803, S2804, S2805, S2880, S2883, S2889, S3000, S3001, S3002, S3004]
related: [S0023, S0045, S0351, S0622]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3876
statement_sha: 720cc570298c7b8f
---

## Statement

Let $k \ge 3$ be fixed (in particular $k \in \{3, 5, 7\}$), set $e_{\mathrm{sh}} = 0$, $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k \log n)$, and fix $d_2^* \ge T_* + 3$ (e.g. $d_2^* = T_* + \lceil\log_2 M\rceil + 6 = O(k \log n)$). For any optimal decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($M = \chi(D^n_k)$), let $\mathcal{P}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_2^*)$ be the family of inclusion-maximal pair flats $A_{l_1} \cap A_{l_2}$ ($\dim A_{12} \le d_2^*$, $e_1 = e_2 \ge 2$) containing a surviving ambient-low 3-cell, and let $\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}(H_{\mathrm{deep}}, d_2^*, T_*)$ be the family of inclusion-maximal affine hulls $F_*(T,a)$ of surviving ambient-low 3-cells ($\dim A_{T,a} \le T_*$, $\dim A_{12} > d_2^*$) not already eliminated by $\delta \ge 3$ extinction/collapse (`S3001(2)`) or core-regular hub absorption (`S3004`). Then:
1. **(Unconditional Ambient-Refined Layer Slicing Inequality):** Every high-dimension deep 2-cell and every ambient-high deep 3-cell ($\dim A_{T,a} > T_*$, including all triples with $\dim A_{123} \ge T_* + 3$) is eliminated at zero closure cost, and
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \bigl|\mathcal{P}_{\mathrm{lo}}^{\max}(H_{\mathrm{deep}}, d_2^*)\bigr| \cdot D_k(d_2^*) + \bigl|\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}(H_{\mathrm{deep}}, d_2^*, T_*)\bigr| \cdot D_k(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k).$$
2. **(Fixed-$k$ Lower Bounds at $k = 3, 5, 7$):** If after modifying an optimal decomposition by $O(n^2)$ stabilizer states, $h_{\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}(H_{\mathrm{deep}}, T_*) \setminus U_{\le T_*}}(k) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}$, then $\chi(D^n_k) = \Omega_{k,\delta}((n/\log n)^k)$ (settling `S0351` at $k = 3$, `S0045` at $k = 5$, and `S0622`/`S0023` at $k = 3, 5, 7$). Moreover, at $k = 5$ (resp. $k = 7$), even the quadratic bound $|\mathcal{T}_{\mathrm{amb\text{-}jump}}^{\max}| = O(M^2)$ with $h_{\mathrm{Ov}_4 \setminus U_{\le T_*}}(k) \le (1-\delta)\binom{n}{k}$ forces $\chi(D^n_5) = \Omega_\delta(n^{5/2}/\log^{5/2} n) = \omega(n^2)$ (settling `S0045`) and $\chi(D^n_7) = \Omega_\delta(n^{7/2}/\log^{7/2} n)$.

## Proof Summary

Combines `S3000` (ambient-high 3-cell elimination closing the low-hull/high-flat gap), `S3001` ($\delta \ge 3$ extinction/collapse and unique parity locking), `S2803(1)` (low-pair absorption into $\mathcal{P}_{\mathrm{lo}}^{\max}$), and `S3004` (core-regular leader-pair hub absorption). See Theorem 7.1 of `attacks/round31-argon/36-leader-pair-absorption-k3-k5.md`.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Overclaimed. Inequality (1) drops S3004-absorbed cells with no cost term; $\Omega((n/\log n)^3)$ does not settle S0351 ($\Omega(n^3)$). First implication of (2) follows from S3000(3). |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Overclaimed (R12); unpaid exclusion clause and the word settling, S0351 is not settled; successors S3876, S3877; S3003 dropped, never invoked.
