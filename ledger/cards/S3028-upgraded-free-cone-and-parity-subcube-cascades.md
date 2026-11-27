---
id: S3028
aliases: [S3028]
kind: theorem
title: Upgraded free-cone coordinate subcube and parity subcube cascades with degree-3(s-1) and incremental block reset
status: refuted
priority: normal
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0065, S2363, S2545, S2560, S2568, S2620, S2880, S2882, S2883, S2884, S2885, S2886, S3020, S3021, S3023, S3024]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: []
tags: [Dicke, free-cone-subcube, parity-subcube, subcube-cascade, degree-reset, round31]
superseded_by: S3889
statement_sha: 4b2f2f9e0689ee21
---

## Statement

In the setting of [[S2884]], [[S2885]], and [[S2886]], with $\psi_*(s) := \min(3(s-1), \lceil 12\sqrt{s\log_2(2s)}\rceil)$ ([[S3020]]):
1. **(Degree-$3(s-1)$ Free-Cone Subcube Self-Reduction and Zero-Penalty Slicing on $\mathcal{Q}_T \cong \mathbb{F}_2^{s_0}$):** For any $T \subseteq [M]$ with $0 \in A_T$ and $s_0 = |C_0(A_T)| > T_*$, let $\mathcal{Q}_T = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \cong \mathbb{F}_2^{s_0}$ and $s_{\mathrm{full}} := |\mathrm{cl}_{\mathrm{fc}}(T) \cap H|$. Whenever $2^{s_0 - \psi_*(s_{\mathrm{full}}) - 1} > \binom{s_0}{k} + |L(\mathcal{Q}_T)| 2^{T_*}$ and $\max_{l \in F_{\mathrm{prop}}^H(\mathcal{Q}_T)} \dim(A_l \cap \mathcal{Q}_T) \le s_0 - \psi_*(s_{\mathrm{full}}) - \lceil\log_2 M\rceil - 2$, we have $g_{\mathrm{full}, \mathcal{Q}_T}^H \equiv 0$ on $\mathcal{Q}_T$, so all $s_{\mathrm{full}}$ pieces in $\mathrm{cl}_{\mathrm{fc}}(T) \cap H$ drop out identically on $\mathcal{Q}_T$, yielding at the exact ambient threshold $T_*$ ([[S3021]]):
   $$\chi(D^n_k) \ge \chi\!\big(D^{s_0}_k\big) + \big|\mathrm{cl}_{\mathrm{fc}}(T) \cap H\big| \qquad \text{and} \qquad \binom{s_0}{k} \le |L(\mathcal{Q}_T)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_T))}(k).$$
2. **(Incremental Block Decoupling Along the Free-Cone Subcube Cascade $\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \mathcal{Q}_1 \supsetneq \dots \supsetneq \mathcal{Q}_R$):** If each intermediate subcube $\mathcal{Q}_j$ ($1 \le j \le R$) in [[S2886]] is either phantom-regular ($g_{\mathrm{full}, \mathcal{Q}_j}^H \equiv 0$, [[S3021]]) or 2-adic core-regular ($g_{\mathrm{full}, \mathcal{Q}_j}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$, [[S3024]]) with incremental full-support block $\Delta F_j := F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_j) \setminus F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_{j-1})$ of size $\Delta s_j = |\Delta F_j|$, then on $\mathcal{Q}_j$ the bad-locus indicator has degree $\le 3(\Delta s_j - 1)$, and at step $R$ the terminal subcube slicing bound $\binom{n_R}{k} \le |L(\mathcal{Q}_R)| D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))}(k)$ holds whenever $n_R > T_*$ (if all steps are phantom-regular or $\Delta s_j \le 2$) or $n_R \ge T_* + 3$ (if all non-phantom steps have $\Delta s_j \le 3$).
3. **(Degree-$3(s-1)$ Parity Subcube Dichotomy on $\mathcal{P}_v(x_0)$):** On $\mathcal{P}_v(x_0) = x_0 + \mathrm{Even}(C_v(A_T))$ ($|C_v(A_T)| = s_v$, $s_{\mathrm{full}} = |\mathrm{cl}_{\mathrm{par}}(T, x_0, v) \cap H|$), if $2^{s_v - 2 - \psi_*(s_{\mathrm{full}})} > \binom{s_v}{r_0} + |L(\mathcal{P}_v(x_0))| 2^{T_*}$ and $g_{\mathrm{full}, \mathcal{P}_v(x_0)}^H \not\equiv 0$, there exists $l' \in H \setminus \mathrm{cl}_{\mathrm{par}}(T, x_0, v)$ with $1 \le \mathrm{codim}_{\mathcal{P}_v(x_0)}(A_{l'} \cap \mathcal{P}_v(x_0)) \le \psi_*(s_{\mathrm{full}}) + \lceil\log_2 M\rceil + 1$.

## Description

Upgrades [[S2884]], [[S2885]], and [[S2886]] by substituting the sharpened degree-$3(s-1)$ codimension function $\psi_*(s)$ ([[S3020]]), zero-penalty phantom slicing ([[S3021]]), and incremental block decoupling ([[S3024]]) into the free-cone and parity subcube restriction cascades.

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 5.2 (Theorem 5.2).

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R12.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Wrong. (1), (3) correct. (2) false as sealed: $\Delta F_1$ omits $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_0)$; all-character decomposition plus a null pair gives $\binom{n_1}{k}\le0$. Definition slip: 
- 2026-10-30 attacks/round35-repair/W2-F-report.md: Wrong; clause (2) false as sealed, $\Delta F_1$ omitted $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_0)$ (R12); successors S3888, S3889, S3890.
