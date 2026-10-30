---
id: S2955
aliases: [S2955]
slug: master-fixed-k7-cubic-and-quartic-superquadratic-dicke-reduction
kind: theorem
title: Master fixed k=7 layer slicing and superquadratic Dicke lower bound under Ov4 or Ov5 control
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S0052, S0065, S0623, S2140, S2343, S2345, S2346, S2805, S2940, S2941, S2943, S2952, S3844]
assumes: []
concludes: []
related: [S0023, S0045, S0622, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: []
tags: [dicke-k7, superquadratic-bound, cubic-bound, zero-crosstalk, ov4, ov5, round31, wave3]
superseded_by: S3852
statement_sha: 8a6e978e6c0788e1
---

## Statement

Let $k = 7$, where $\binom{n}{7} = \Theta(n^7)$ and $D_7(T) = \sum_{j=0}^3 \binom{7}{2j}\binom{T - 7 + j}{j} = 1 + 21(T - 6) + 35\binom{T - 5}{2} + 7\binom{T - 4}{3} = \Theta(T^3)$ (`S2140`). Set $e_{\mathrm{sh}} = 0$, $T_*^{(3)} := a_2 - 1 + 18 = O(\log n)$, and $T_*^{(4)} := a_3 - 1 + 25 = O(\log n)$. Then for any optimal decomposition $\mathbf{1}_{\Lambda_7} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($M = \chi(D^n_7)$):

1. (**Unconditional cubic-in-$M$ layer slicing inequality off $\mathrm{Ov}_4$ at $k = 7$: zero pair blowup and zero high-3-cell blowup**) By `S2802` and `S2805`, since `S2343` eliminates all 1-cells and 2-cells without creating any pairwise flats and `S2802` eliminates all high-dimension 3-cells ($\dim F_*(T,a) > T_*^{(3)}$) at zero cost while every low-dimension 3-cell has at most $2$ parity hulls of dimension $\le T_*^{(3)}$, we have unconditionally:
   $$\binom{n}{7} \le \Big(|L| + \big|\mathcal{F}_{\mathrm{lo, act}}^{\max}(H_{\mathrm{deep}}, 3, T_*^{(3)})\big|\Big) D_7(T_*^{(3)}) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}}(7) \;\le\; \left(M + 2\binom{M}{3}\right) D_7(T_*^{(3)}) + h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}}(7).$$
   Consequently, without needing any collapse of the $\binom{M}{3}$ low-dimension 3-cells, if $h_{\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}}(7) \le (1 - \delta)\binom{n}{7}$ for some constant $\delta > 0$, then
   $$\chi(D^n_7) = M = \Omega_\delta\!\left(\frac{n^{7/3}}{\log n}\right) = \Omega_\delta\big(n^{2.333\dots}\big) \gg n^2,$$
   which immediately implies a super-quadratic magic-state stabilizer rank lower bound $\chi(T^{\otimes n}) = \Omega(n^{7/3}/\log n)$ via `S0623` (`S0622` $\implies$ `S0023`).

2. (**Quartic-to-cubic collapse off $\mathrm{Ov}_5$ at $k = 7$ via `S2941`, `S2943`, `S2947`, and `S2952`**) At cutoff $T_*^{(4)} = a_3 - 1 + 25$ and triple threshold $d_3^* = T_*^{(4)} + c_* + 1 = O(\log n)$, all high-dimension 3-cells and 4-cells ($\dim F_*(T,a) > T_*^{(4)}$) and all domino-paired Type $(2+2)$ and Type $(4)$ 4-cells (`S2952`) are eliminated at zero closure cost, while every realized low-dimension 4-cell inside a low triple ($\dim A_{123} \le d_3^*$) is absorbed into $A_{123}$ (`S2947`(2)):
   $$\binom{n}{7} \le \left(M + 2\binom{M}{3}\right) D_7(d_3^*) + \big|\mathcal{T}_{4, \mathrm{jump, unpaired}}^{\max}(H_{\mathrm{deep}}, d_3^*, T_*^{(4)})\big| D_7(T_*^{(4)}) + h_{\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}}(7).$$
   Hence if $|\mathcal{T}_{4, \mathrm{jump, unpaired}}^{\max}| = O(M^3)$ and $h_{\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}}(7) \le (1 - \delta)\binom{n}{7}$, we again obtain $\chi(D^n_7) = \Omega_\delta(n^{7/3}/\log n) \gg n^2$.

## Description

Exploits the $k = 7$ layer growth $\binom{n}{7} = \Theta(n^7)$ with $D_7(T_*) = \Theta((\log n)^3)$ (`S2140`): because $7/3 > 2$, even the uncollapsed cubic low-3-cell count $2\binom{M}{3} = O(M^3)$ in `S2802` suffices to yield a super-quadratic lower bound $\chi(D^n_7) = \Omega(n^{7/3}/\log n) \gg n^2$ (`S0622` $\implies$ `S0023`) as soon as $\mathrm{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(3)}}$ has shadow $\le (1-\delta)\binom{n}{7}$ (or off $\mathrm{Ov}_5$ when low 4-cells are absorbed into triples via `S2947`(2)).

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 7, Theorem 7.2).

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R09.md`): Overclaimed. "$\Omega_\delta(n^{7/3}/\log n)=\Omega_\delta(n^{2.333\dots})$" drops a log the proof keeps. Clause 1 inequality correct (route 26 Thm 3.1(2)); clause 2 has S2954's paired-cell $\delta=2$ gap. |
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Overclaimed, unproved not refuted; sealed $D_7=\Theta(T^3)$ is no capacity, proved rate $n^{7/3}/(\log n)^{7/3}$ (S3852, S3853); S2947 re-pointed, containment only.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
