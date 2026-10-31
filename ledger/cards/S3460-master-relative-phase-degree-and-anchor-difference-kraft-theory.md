---
id: S3460
title: Master Relative-Phase Degree Bound, Universal In-Layer Anchor Difference Formula, and Active-Cell Kraft Downward Induction
kind: theorem
status: refuted
priority: high
tags: [2-adic, flat-web, relative-phase, degree-bound, reed-muller, kraft-inequality, anchor-difference, writeup]
uses: [S0047, S2240, S2620, S2621, S3761, S3762, S3765, S3768, S3770, S3772, S3760, S3861]
related: [S0622, S0023, S4030]
proofs: [attacks/round32-krypton/11-writeup-2adic-flat-web-and-single-flat-log-law.md, writeup/flat_web_slicing_and_log_law.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4281
statement_sha: 3ee4872848c68445
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($c_l \in \mathbb{Q}(i) \setminus \{0\}$) be an exact stabilizer flat-phase decomposition of the weight-$k$ Dicke state on $\mathbb{F}_2^n$, and fix a threshold $T_* \ge 0$ splitting $I = L \sqcup H$ into $L = \{l : \dim A_l \le T_*\}$ and $H = \{l : \dim A_l > T_*\}$. For any non-empty $T = \{l_1, \dots, l_m\} \subseteq H$ ($m = |T| \ge 1$) on $A_T = \bigcap_{l \in T} A_l$ ($d = \dim_{\mathbb{F}_2} A_T$), let $g_T^H(x) := \sum_{l \in T} c_l \tau_l(x)$, let $\rho_T(A_T) := \dim_{\mathbb{C}}\operatorname{span}_{\mathbb{C}}\{\tau_l|_{A_T} : l \in T\} \le m$, and let $r_{\lambda,\mathrm{rel}}(T, A_T) := \dim_{\mathbb{F}_2}\operatorname{span}_{\mathbb{F}_2}\{(\lambda_l - \lambda_{l_1})|_{A_T} \bmod 2 : l \in T\} \le \rho_T(A_T) - 1 \le m - 1$.

1. **Unconditional Relative-Phase Degree Bound (`S2620`):** For any $\mu_4$-invariant subset $\mathcal{S} \subseteq \mathbb{C}$ ($\mu_4 \cdot \mathcal{S} = \mathcal{S}$), the boolean indicator $P_{T,\mathcal{S}}(x) := \mathbf{1}_{\{g_T^H(x) \in \mathcal{S}\}}$ on $A_T \cong \mathbb{F}_2^d$ has $\mathbb{F}_2$-polynomial degree
   $$
   \deg_{\mathbb{F}_2}(P_{T,\mathcal{S}}) \le D_T := 2\big(\rho_T(A_T) - 1\big) + r_{\lambda,\mathrm{rel}}(T, A_T) \le 3\big(\rho_T(A_T) - 1\big) \le 3(m - 1),
   $$
   independent of $E_{\max} = \max_l(-v_\varpi(c_l))$. On each relative parity subflat $A_{T,a} = \{x \in A_T : (\lambda_{l_j} - \lambda_{l_1})(x) \equiv a_j \pmod 2\}$, $\deg_{\mathbb{F}_2}(P_{T,\mathcal{S}}|_{A_{T,a}}) \le 2(\rho_T(A_T) - 1) \le 2(m - 1)$.
2. **Exact Outside-Layer Zero-Vanishing and Active-Cell Kraft Sum Rule (`S2621`–`S2622`):** On $C_T^H \setminus U_{\le T_*}$, $P_T^{\ne 0}(x) := \mathbf{1}_{\{g_T^H(x) \ne 0\}} = \mathbf{1}_{\Lambda_k}(x)$. Whenever $\Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, the incident punctures $\mathcal{I}_H(T) = \{l' \in H \setminus T : A_T \cap A_{l'} \ne \emptyset\}$ with $c_{l'}(T) = \operatorname{codim}_{A_T}(A_T \cap A_{l'}) \ge 1$ satisfy
   $$
   \sum_{l' \in \mathcal{I}_H(T)} 2^{-c_{l'}(T)} \ge \frac{|U_T^H|}{2^d} \ge 2^{-D_T} - \frac{D_k(d) + |A_T \cap U_{\le T_*}|}{2^d} \ge 2^{-3(m-1)} - \frac{D_k(d) + |L|\,2^{T_*}}{2^d}.
   $$
3. **Universal In-Layer Anchor Difference Formula (`S2981`):** For each parity vector $a \in \mathbb{F}_2^{m-1}$ with $\Omega_{T,a}^\circ = \Omega_T^\circ \cap A_{T,a} \ne \emptyset$, fix an anchor $x_0 \in \Omega_{T,a}^\circ$, set $\eta_0 = \overline{\tau_{l_1}(x_0)} \in \mu_4$ and $\zeta_{1j}^* = \overline{\tau_{l_1}(x_0)}\tau_{l_j}(x_0) \in \mu_4$, and let $F_*(T, a) := \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ) \subseteq A_{T,a}$. Then there exist unique boolean polynomials $\hat{q}_{1j} : F_*(T, a) \to \{0,1\}$ of $\mathbb{F}_2$-degree $\le 2$ with $\hat{q}_{1j}(x_0) = 0$ such that for all $x \in F_*(T, a)$,
   $$
   \overline{\tau_{l_1}(x)}\, g_T^H(x) = \eta_0 - 2\sum_{j=2}^m \hat{q}_{1j}(x)\, c_{l_j}\zeta_{1j}^*.
   $$
   In particular, $P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ ($D_T^*(a) = 0$, zero Reed–Muller loss) on all shallow cells ($e_j \le 1$), all active deep 2-cells ($m=2, e_1=e_2 \ge 3$), and all active deep 3-cells ($m=3, e_1=e_2 > e_3 \ge 1$) with $e_1, e_3 \ne 2$, while $|\operatorname{supp}(P_T^{\ne 0}|_{F_*(T,a)})| \ge \frac{1}{4}|F_*(T,a)|$ across all active deep 3-cells.

## Proof

Synthesized with complete self-contained proofs in Section 2 (Theorems 2.1–2.6) of `writeup/flat_web_slicing_and_log_law.tex`.

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N87.md`, under this card.

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 11 and 12, Agents 11 and 12): verdict Minor: faithful to S2620 and the Kraft chain; compound Status unchanged.
- 2026-10-30 attacks/round35-repair/recard-35-report.md: sealed clause 3 is the route's form; 'unique' means the relation of S3761, not the displayed formula alone.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2980 re-pointed to S3760, S3861; uses edge only, no citation in text.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: clause 2 has no thresholds and is S2621(2) plus a union bound; the sealed citation of S2622 is not needed.
- 2026-10-30 attacks/round36-referee/Z4-report.md: its three clauses are S2620, S2621 and the anchor formula; S2623, S2624 are only named in the route's list of section 2 theorems.
- 2026-10-30 Its three clauses are S2620, S2621 and the anchor formula; the writeup cites S0052 only as motivation; attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N87.md`): Wrong. Only the word "unique": the display alone does not determine the tuple $\hat q_{1j}$ (explicit $n=2$, $m=3$ example). All other mathematics stands. Deprecating with a one-word successor fits. |
- 2026-10-31 Round 36: 'unique' fails for the display alone (attacks/round36-referee/referee-N87.md); it holds for the relation; all else stands; successor S4281, see attacks/round36-referee/Y12-report.md.
