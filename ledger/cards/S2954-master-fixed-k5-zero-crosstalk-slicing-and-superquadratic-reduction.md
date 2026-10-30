---
id: S2954
aliases: [S2954]
slug: master-fixed-k5-zero-crosstalk-slicing-and-superquadratic-reduction
kind: theorem
title: Master fixed k=5 layer slicing inequality with zero-cost high 3-cell and 4-cell elimination
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S0052, S0065, S0623, S2140, S2343, S2345, S2346, S2803, S2805, S2940, S2941, S2943, S2947, S2949, S2952]
assumes: []
concludes: []
related: [S0023, S0045, S0622, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: []
tags: [dicke-k5, layer-slicing, zero-crosstalk, superquadratic-bound, ov4, ov5, round31, wave3]
superseded_by: S3850
statement_sha: 86cec5be223fee84
---

## Statement

Let $k = 5$, set $e_{\mathrm{sh}} = 0$, $T_*^{(3)} := a_2 - 1 + 13$, and $T_*^{(4)} := a_3 - 1 + 18 = O(\log n)$. For any optimal stabilizer decomposition $\mathbf{1}_{\Lambda_5} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($M = \chi(D^n_5)$), define $L, H_{\mathrm{deep}}$ at cutoff $T_*^{(4)}$ with congruence-class pair-web exchange $\widetilde{G}_H^{(2)}$ (`S2952`), and fix thresholds $d_2^* \ge d_3^* \ge T_*^{(4)} + 1$. Let $\mathrm{Ov}_4^{\mathrm{unpaired, lo}}(H_{\mathrm{deep}}, T_*^{(4)})$ denote the union of only those realized low-dimension 4-cell parity fibres $\Omega_{T,a}^\circ$ ($\dim F_*(T,a) \le T_*^{(4)}$) not absorbed by the domino pair-web exchange of `S2952`. Then:

1. (**Unconditional $k = 5$ hybrid pair/triple/4-cell slicing inequality off $\mathrm{Ov}_5$**)
   $$\binom{n}{5} \le |L| D_5(T_*^{(4)}) + \big|\mathcal{P}_{2,\mathrm{lo}}^{\max}(d_2^*)\big| D_5(d_2^*) + \big|\mathcal{P}_{3,\mathrm{lo}}^{\max}(d_3^*)\big| D_5(d_3^*) + \Big(\big|\mathcal{T}_{3,\mathrm{jump}}^{\max}\big| + \big|\mathcal{T}_{4,\mathrm{jump, unpaired}}^{\max}\big|\Big) D_5(T_*^{(4)}) + h_{\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}}(5),$$
   where $D_5(T) = 1 + 10(T - 4) + 5\binom{T - 3}{2} = \frac{5}{2}T^2 - \frac{25}{2}T + 16 = \Theta(T^2)$ (`S2140`).

2. (**Sufficient conditions for super-quadratic $\chi(D^n_5) = \Omega(n^{5/2} / \log n)$ and near-dimension $\chi(D^n_5) = \Omega(n^5 / \log^2 n)$**)
   - If the combined shadow of $\mathrm{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*^{(4)}}$, low triples $\mathcal{P}_{3,\mathrm{lo}}^{\max}(d_3^*)$, and jump 3-cells/4-cells is bounded by $(1 - \delta)\binom{n}{5}$ with $d_2^* = O(\log n)$, then $\binom{n}{5} \le \delta^{-1}(M + \binom{M}{2}) D_5(d_2^*)$, yielding
     $$\chi(D^n_5) = \Omega_\delta\!\left(\frac{n^{5/2}}{\log n}\right) \gg n^2 \qquad (\text{settling } \mathrm{S0045},\ \mathrm{S0622},\ \mathrm{S0023}).$$
   - If the combined shadow of $\mathrm{Ov}_3^{\mathrm{lo}}, \mathrm{Ov}_4^{\mathrm{unpaired, lo}},$ and $\mathrm{Ov}_5 \setminus U_{\le T_*^{(4)}}$ is at most $(1 - \delta)\binom{n}{5}$, then $\chi(D^n_5) \ge \delta\binom{n}{5} / D_5(T_*^{(4)}) = \Omega_\delta(n^5 / \log^2 n)$.

## Description

Synthesizes the zero-crosstalk 3-cell (`S2802`) and 4-cell (`S2941`) high-hull elimination theorems, hierarchical low-pair/low-triple absorption (`S2947`, `S2949`), and congruence-class domino absorption (`S2952`) at fixed $k = 5$ (`S0045`), where $D_5(T) = \Theta(T^2)$.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 7, Theorem 7.1).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R09.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R09.md`): Wrong. Sealed closed form of $D_5$ is false: $D_5(6)=36$, not $31$. Also a gap: high 3-cell corrections need not vanish on paired $\delta=2$ 4-cells, so the "unpaired" exemption is unproved. |
- 2026-10-30 attacks/round35-repair/W2-D-report.md: Wrong; clause 1 is S3846 at $k=5$, $\mu_0=4$, $\bar e=4$, $T_*=a_N+17$; successors S3850, S3851; the false identity $D_5(6)=31$ is gone.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
