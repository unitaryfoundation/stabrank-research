---
id: S3106
aliases: [S3106]
kind: theorem
title: "Leader-pair absorption at k = 7 boosts conditional Dicke stabilizer rank to n^(7/2)"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S0052, S0065, S2241, S2343, S2346, S2401, S2800, S2803, S2805, S3100, S3101]
assumes: []
concludes: []
related: [S0622, S0023, S3103, S3104]
proofs: [attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md]
tags: [dicke-layer, k-7, leader-pair-absorption, super-cubic]
superseded_by: S3912
statement_sha: e437f98f0d80a0cd
---

## Statement

Let $k = 7$ and $n \ge 14$. Set $T_* = \lceil \log_2 \binom{n}{7} \rceil + 17$ and $d_2^* := T_* + \lceil \log_2 M \rceil + 2 = O(\log n)$. For any exact stabilizer decomposition of $\mathbf{1}_{\Lambda_7}$ of rank $M = |I| \le \binom{n}{7}$, let $\mathcal{P}_{\mathrm{lead}}(H_{\mathrm{deep}})$ denote the set of equal-valuation deep pairs $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ with $-v_\varpi(c_{l_1}) = -v_\varpi(c_{l_2}) \ge 3$, partitioned into $\mathcal{P}_{\mathrm{lo}} = \{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{lead}}(H_{\mathrm{deep}}) : \dim(A_{l_1} \cap A_{l_2}) \le d_2^*\}$ and $\mathcal{P}_{\mathrm{hi}} = \mathcal{P}_{\mathrm{lead}}(H_{\mathrm{deep}}) \setminus \mathcal{P}_{\mathrm{lo}}$.

1. **Unconditional Leader-Pair Slicing at $k = 7$:**
   $$\binom{n}{7} \le |L| D_7(T_*) + |\mathcal{P}_{\mathrm{lo}}| D_7(d_2^*) + \left(\sum_{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hi}}} 2\, m_{\mathrm{lo}}(l_1, l_2)\right) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7),$$
   where $m_{\mathrm{lo}}(l_1, l_2)$ is the number of third flats $l_3 \in H_{\mathrm{deep}}$ ($-v_\varpi(c_{l_3}) \le -v_\varpi(c_{l_1})$) such that $T = \{l_1, l_2, l_3\}$ has an active low-dimension 3-cell ($\dim F_*(T, a) \le T_*$).

2. **Boost to $\tilde{\Omega}(n^{7/2})$ without Tower Cutoff:**
   If $\sum_{\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hi}}} m_{\mathrm{lo}}(l_1, l_2) = O(M^2)$ (in particular if $m_{\mathrm{lo}}(l_1, l_2) = 0$ for all $\{l_1, l_2\} \in \mathcal{P}_{\mathrm{hi}}$) and $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \le (1 - \delta)\binom{n}{7}$, then
   $$M \ge \Omega_\delta\!\left(\frac{n^{7/2}}{(\log n)^{7/2}}\right) = \Omega_\delta\!\left(n^{3.5 - o(1)}\right).$$

## Description

Specializes `S2803` and `S2805(2)` to $k = 7$ with the redundant tower cutoff hypothesis removed by `S3100`. When high-dimension leader-pair flats ($\dim(A_{l_1} \cap A_{l_2}) > d_2^*$) host at most $O(M^2)$ active low-dimension 3-cells in total, absorbing low-dimension 3-cells on $\mathcal{P}_{\mathrm{lo}}$ into their parent pair flats collapses the $\binom{M}{3}$ triple count to $O(M^2)$, boosting the conditional $k = 7$ rank lower bound from $\tilde{\Omega}(n^{7/3})$ to $\tilde{\Omega}(n^{7/2})$.

## Evidence

Proved in `attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md` (Section 7, Theorem 7.1).

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Overclaimed. $H_{\mathrm{deep}}$ undefined. Route's $H_{\ge3}$ at $a_N+17$ leaves defects with shallow third pieces uncovered; S2803/S2805 give only $H_{\mathrm{deep}}=\{v_\varpi\le-1\}$, where Part 1 holds. Part 
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Overclaimed; with $H_{\mathrm{deep}}=H_{\ge3}$ defined and the S3000 web, Part 1 holds at $T\ge31$; Part 2 is arithmetic.
