---
id: S3044
aliases: [S3044]
kind: theorem
title: "Hull compression of ambient free cones into hull swap classes and global elimination of the free-cone branch across H_deep"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-38
uses: [S0047, S0052, S1640, S2140, S2240, S2343, S2345, S2346, S2401, S2420, S2540, S2541, S2560, S2562, S2567, S2726, S2742, S2761, S2763, S2820, S2821, S2826, S3041, S3042, S3043]
related: [S0023, S0045, S0351, S0622, S2149, S3040, S3045]
proofs: [attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md]
tags: [dicke, layer-hull, free-cone-elimination, hull-swap-class, component-collapse, ov3, round31]
superseded_by: S3899
statement_sha: 98e3414f80d1010d
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 2$). For any non-empty flat $A_T = \bigcap_{l \in T} A_l \subseteq \mathbb{F}_2^n$ with $A_T \cap \Lambda_k \ne \emptyset$, let $A_T^{(k)} = \mathrm{aff}(A_T \cap \Lambda_k)$ have hull dimension $d^{(k)}(A_T)$, core size $r_1 = |F_1(A_T^{(k)})|$, and maximum hull swap class size $s_{\max}^{(k)}(A_T)$ ([[S2820]], [[S2821]]). Then:

1. **(Exact Identification of $\mathrm{aff}(\Lambda_k^{\mathrm{cone}}(A_T))$ and Compression of $C_0(A_T)$ into a Single Hull Swap Class):** Suppose $0 \in A_T$ and $s_0(A_T) \ge k + 1$. Then $\Lambda_k^{\mathrm{cone}}(A_T) = \mathcal{Q}_0(A_T) \cap \Lambda_k$ has affine hull equal to the $(s_0(A_T) - 1)$-dimensional parity subflat
   $$\mathrm{aff}\!\big(\Lambda_k^{\mathrm{cone}}(A_T)\big) = \mathcal{Q}_0^{\mathrm{par}}(A_T) := \big\{y \in \mathcal{Q}_0(A_T) : |y| \equiv k \pmod 2\big\} \subseteq A_T^{(k)} \cap \mathcal{Q}_0(A_T),$$
   with direction subspace $\mathrm{dir}(\mathcal{Q}_0^{\mathrm{par}}(A_T)) = \mathrm{Even}(C_0(A_T)) \times \{0\} \subseteq \mathrm{dir}(A_T^{(k)})$ of dimension $s_0(A_T) - 1 \le d_{\mathrm{pair}}^{(k)}(A_T) \le d^{(k)}(A_T)$. Consequently, every weight-2 swap $e_i + e_j$ ($i, j \in C_0(A_T)$) lies in $\mathrm{dir}(A_T^{(k)})$, so the entire ambient free cone $C_0(A_T)$ collapses into a single hull swap class $C_{w_0}(A_T^{(k)}) = C_0(A_T)$ of $A_T^{(k)}$ with size
   $$s_0(A_T) = s_{w_0}^{(k)}(A_T) \le s_{\max}^{(k)}(A_T) \le \min\!\Big(\max\big(s_0(A_T),\, s_{\max}(A_T)\big),\;\; (k - r_1)\big(d^{(k)}(A_T) + 1\big)\Big),$$
   while $C_0(A_T^{(k)}) = \emptyset$ ([[S2820]]).

2. **(Global Elimination of the $\binom{s_0(A_T)}{k}$ and $\binom{s_0(A_T)}{k-1}$ Branches on Active Cells):** Let $\mu_0 \ge 1$, fix $T_* \ge 0$, and let $T \subseteq H$ ($1 \le |T| \le \mu_0$) be an active cell with $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$ such that for some $x_0 \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$, every proper flat-closed superset $T' \supsetneq T$ in $H$ meeting $(E_{\ker}^{(0)}(x_0) \setminus \{x_0\}) \setminus U_{\le T_*}$ satisfies $\dim(E_{\ker}^{(0)}(x_0) \cap A_{T'}) \le d_{\mathrm{cut}}(|T| + 1)$ ([[S2763]], [[S3042]]). Then $s_0(A_T), s_{\max}(A_T), s_{\max}^{(k)}(A_T) \le d_{\mathrm{cut}}(|T|) + k = O_{k, \mu_0}(\log(n M))$ (and $s_0(A_T) \le d_{\mathrm{cut}}^{\mathrm{fc}}(|T|) + k$ via [[S3042]](3) when $x_0 \in \Lambda_k^{\mathrm{cone}}(A_T) \cup (Q_1(A_T) \cap \Lambda_k)$), and by [[S2821]](3) the $\binom{s_0(A_T)}{k}\mathbf{1}_{0 \in A_T}$ and $s_1(A_T)\binom{s_0(A_T)}{k-1}\mathbf{1}_{0 \notin A_T}$ terms vanish identically on $A_T^{(k)}$:
   $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k\big| \le |A_T \cap \Lambda_k| \le \left(1 + c_k s_{\max}^{(k)}(A_T)\right) D_{k - 1 - r_1}\!\big(d^{(k)}(A_T)\big) \le \big(1 + c_k(d_{\mathrm{cut}}(|T|) + k)\big) D_{k-1}\!\big(d^{(k)}(A_T)\big),$$
   where $c_k = \frac{k-1}{2} + \frac{1}{k}$.

3. **(Triple-Locked Elimination of the Free-Cone Branch on $\mathrm{Ov}_3(H_{\mathrm{deep}})$ in [[S2346]] at Fixed $k \in \{3, 5, 7\}$):** In the setting of [[S2346]] at $e_{\mathrm{sh}} = 0$ and $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k\log n)$, for every active deep 3-cell $T \in \binom{H_{\mathrm{deep}}^{(0)}}{3}$ ($e_1 = e_2 > e_3 \ge 1$ by [[S2401]]) with $\Omega_T^{\mathrm{cone}}(k) := (C_T^{\mathrm{deep}} \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T) \ne \emptyset$:
   - **(i) Upward Subcube Degree-2 Cap ([[S3042]]):** for any $x_0 \in \Omega_T^{\mathrm{cone}}(k)$, $s_0(A_T) \le \max_{l_4 \in H_{\mathrm{deep}} \setminus T} \dim(Q_{\mathrm{fc}}^{(0)}(x_0) \cap A_{T \cup \{l_4\}}) + k + 3 + \lceil \log_2 M \rceil$ and $|\Omega_T^{\mathrm{cone}}(k)| \le \binom{s_0(A_T)}{k}$;
   - **(ii) Layer-Hull Swap Compression ([[S2821]] + (1)):** $|\Omega_T^{\mathrm{cone}}(k)| \le |A_T \cap \Lambda_k| \le (1 + c_k s_{\max}^{(k)}(A_T)) D_{k-1}(d^{(k)}(A_T))$;
   - **(iii) Lower-Shell $\mathrm{Ov}_4(H_{\mathrm{deep}})$ Puncture Bound ([[S2742]] + [[S3041]]):** $|\Omega_T^{\mathrm{cone}}(k)|$ is bounded by the lower-shell puncture polynomials of [[S2742]](2) and [[S3041]](3) in $W_1^{\mathrm{ext}}(A_T), W_2^{\mathrm{ext}}(A_T), W_{k+1}^{\mathrm{ext}}(A_T)$ (and $W_3^{\mathrm{ext}}(A_T)$ at $k = 7$).

## Description

Synthesizes [[S2820]]–[[S2821]] (layer-hull free-cone vanishing), [[S2761]]–[[S2763]] (singleton pinning), and [[S3041]]–[[S3043]] to show that whenever $s_0(A_T) \ge k + 1$, the affine span of $\Lambda_k^{\mathrm{cone}}(A_T)$ is the $(s_0(A_T)-1)$-dimensional parity subflat $\mathcal{Q}_0^{\mathrm{par}}(A_T) \subseteq A_T^{(k)}$, which compresses the entire ambient free cone $C_0(A_T)$ into a single hull swap class $C_{w_0}(A_T^{(k)}) = C_0(A_T)$ of size $s_0(A_T) \le s_{\max}^{(k)}(A_T) = O(\log n)$ and eliminates the degree-$k$ binomial $\binom{s_0(A_T)}{k}$ across all active cells.

## Evidence

Proved in `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md` Section 5 (Theorem 5.1) and verified in `scripts/r31_38_free_cone_global_elimination_check.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R13.md`, under this card.

## History

- 2026-10-22 created and proved in Round 31 Wave 3 by Agent 38.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Wrong. Clause 3(i), (iii) fail for cells with shallow pieces: explicit decomposition has $s_0=n$, $|\Omega|=1$, all $W_w=0$, right side $O_k(\log n)$. Clause 2's fc-bound and $O(\log nM)$ also unproved. Clau
- 2026-10-30 attacks/round35-repair/W2-F-report.md: Wrong; clauses (3)(i), (iii) false for cells with shallow pieces (R13), no successor; (3)(ii) is S2821(3); clause (1) is S3898, clause (2) is S3899.
