---
id: S3101
aliases: [S3101]
kind: theorem
title: "Unconditional fixed-k = 7 layer slicing inequality and 4-overlap density forcing"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S0052, S0065, S2240, S2343, S2345, S2346, S2640, S2800, S2801, S2805, S3100]
assumes: []
concludes: []
related: [S0622, S0023, S0623]
proofs: [attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md]
tags: [dicke-layer, k-7, super-quadratic, zero-crosstalk, 4-overlap-forcing]
superseded_by: S3908
statement_sha: f5b67dc85d72f3b7
---

## Statement

Let $k = 7$ and $n \ge 14$. Set the unconditional polylogarithmic dimension threshold
$$T_* := \left\lceil \log_2 \binom{n}{7} \right\rceil + 17 \le 7\lceil \log_2 n \rceil + 17.$$
For every exact stabilizer decomposition $\mathbf{1}_{\Lambda_7} = \sum_{l \in I} c_l \phi_l$ of rank $M = |I|$ (after whole-sum scale reduction into $R[\varpi^{-1}]$), let $L = \{l \in I : \dim A_l \le T_*\}$, $H = I \setminus L$, and $H_{\mathrm{deep}} = \{l \in H : -v_\varpi(c_l) \ge 3\}$.

1. **Unconditional Layer-7 Slicing Inequality:**
   $$\binom{n}{7} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo,act}}^{\max}(H_{\mathrm{deep}}, 3, T_*)\big|\Big) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \le \left(M + 2\binom{|H_{\mathrm{deep}}|}{3}\right) D_7(T_*) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7),$$
   where $D_7(T_*) = \sum_{j=0}^7 \binom{T_*}{j} = \Theta((\log n)^7)$.

2. **Unconditional $1 - o(1)$ Density Forcing into $\mathrm{Ov}_4(H_{\mathrm{deep}})$:**
   Whenever $M = o\!\left(n^{7/3} / (\log n)^{7/3}\right)$ (and in particular whenever $M \le n^{2+\varepsilon}$ for any $0 \le \varepsilon < 1/3$), the combined contribution of all low pieces, all deep 1-cells, all deep 2-cells, all high-dimension 3-cells, and all $\binom{|H_{\mathrm{deep}}|}{3}$ low-dimension 3-cells satisfies
   $$\left(M + 2\binom{|H_{\mathrm{deep}}|}{3}\right) D_7(T_*) = O\!\left(M^3 (\log n)^7\right) = o\!\left(\binom{n}{7}\right),$$
   forcing a $1 - o(1)$ fraction of $\Lambda_7$ into the 4-way deep overlap locus:
   $$h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \ge \big(1 - o(1)\big)\binom{n}{7}.$$

3. **Super-Quadratic Rank Criterion at $k = 7$:**
   If $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(7) \le (1 - \delta)\binom{n}{7}$ for some constant $\delta \in (0, 1]$, then
   $$M \ge \left(\frac{3\delta}{2} \frac{\binom{n}{7}}{D_7(T_*)}\right)^{1/3} = \Omega_\delta\!\left(\frac{n^{7/3}}{(\log n)^{7/3}}\right) = \Omega_\delta\!\left(n^{2.333\dots}\right) \gg n^2.$$

## Description

Demonstrates the key fixed-$k = 7$ advantage over $k \in \{3, 5\}$: because $\binom{n}{7} = \Theta(n^7)$ dominates the worst-case cubic 3-cell sum $2\binom{M}{3} D_7(T_*) = \Theta(M^3 \log^7 n)$ for all $M = o(n^{7/3}/\log^{7/3} n)$, one never needs to avoid the $\binom{M}{3}$ sum over low-dimension 3-cells to achieve a super-quadratic stabilizer rank lower bound at $k = 7$. Every multiplicity $m \in \{1, 2, 3\}$ is unconditionally negligible below $n^{7/3}/\log^{7/3} n$, leaving only $\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}$.

## Evidence

Proved in `attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md` (Section 3, Theorem 3.1).

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Overclaimed. The source gives $H_{\ge1}$ at $T_*=a_N+17$, or $H_{\ge3}$ at $a_N+24$; the seal mixes $H_{\ge3}$ with $a_N+17$. Clause 3's "$=\Omega_\delta(n^{2.333\dots})$" is false as written. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Overclaimed; $H_{\ge3}$ at $a_N+17$ is proved for $n\ge16$ through S3621, $n=14,15$ open; clause 3 drops a logarithm.
