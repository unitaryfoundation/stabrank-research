---
id: S2800
slug: point-anchored-in-layer-slice-vanishing-deep-3cells
title: Point-anchored in-layer slice vanishing and degree-6 collapse on deep 3-cells
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [k-general, carry, 2-adic, affine-slices, reed-muller, ov3, real-projective-stabilizer]
uses: [S2401]
related: [S2108]
proofs: [attacks/round31-argon/26-point-anchored-hyperplane-ov3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S4124
statement_sha: 4cbb0bf69b25f065
---

## Statement

Let $n \ge k \ge 2$, let $f = \sum_{l=1}^M c_l \phi_l$ satisfy $f|_{\Lambda_k} = \delta_{0^n}$ in normalized 2-adic tower form with $e_l = -v_2(c_l) + \tfrac{1}{2}\dim A_l$, and let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ be a realized deep 3-cell with ordered depths $e_1 = e_2 > e_3 \ge 1$ and depth gap $\delta = e_1 - e_3 \ge 1$. Let $W \subseteq C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ be any affine $d_0$-subflat ($d_0 \ge 1$) on which $B_l \cap W = \emptyset$ for all $l \in H_{\mathrm{deep}} \setminus T$.

1. (**Hyperplane phase alignment to $\mu_4 \cdot \mathrm{Stab}_{\mathbb{R}}$**) By leader-pair phase locking (`S2401`), on $W \cap \Lambda_k$ we have $\lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b_{12} \pmod 2$ for a constant $b_{12} \in \{0,1\}$. On the affine subflat $W_{\mathrm{par}} := \{x \in W : \lambda_{l_1}(x) - \lambda_{l_2}(x) \equiv b_{12} \pmod 2\}$ of dimension $d_{\mathrm{par}} \in \{d_0 - 1, d_0\}$, define the linear functional $L_3(x) := \lambda_{l_3}(x) - \lambda_{l_1}(x) \bmod 2$ and partition $W_{\mathrm{par}}$ into the $\le 2$ affine subflats
   $$W_a := \{x \in W_{\mathrm{par}} : L_3(x) = a\} \qquad (a \in \{0,1\})$$
   of dimension $d_a \ge d_0 - 2$ (and if $\delta = 1$ with $b_{12} \equiv 1 - 2\theta_{12} \pmod 4$, by `S2403` only one parity $a = a_*$ can intersect $\Lambda_k \setminus \{0^n\}$, on which $d_{a_*} \ge d_0 - 1$). On each non-empty $W_a$, fixing a basepoint $x_a \in W_a$ and setting $\zeta_a := i^{\lambda_{l_1}(x_a)} \in \mu_4$, all three normalized phases $\zeta_a^{-1} \tilde{\phi}_{l_r}|_{W_a}$ ($r=1,2,3$) are pure real signs $\pm 1$, so the restricted 3-term tail sum $V_{W_a} := \zeta_a^{-1} \sum_{r=1}^3 \alpha_{l_r} \tilde{\phi}_{l_r}|_{W_a}$ lies in the real projective stabilizer space $\mathrm{Stab}_{\mathbb{R}}(W_a)$ with $s_{\mathbb{R}}(3) = 2$ (`S0047`).

2. (**Universal depth bound and unpunctured slice vanishing**) On each non-empty $W_a$, the maximum 2-adic valuation of a non-zero value of $V_{W_a}$ satisfies
   $$a_{\max}(V_{W_a}) \le e_{\mathrm{sh}} + s_{\mathbb{R}}(3) = e_{\mathrm{sh}} + 2,$$
   where $e_{\mathrm{sh}} = \max(0, T_* - e_3)$ is the shallow-absorption shift from `S2343`. Consequently, if $e_1 > T_* + 2$ (which holds automatically whenever $e_1 \ge a_2 > T_* + 2$), then $a_{\max}(V_{W_a}) < e_1$; if $d_a \ge T_* + 1$, then $W_a \cap (\Lambda_k \setminus \{0^n\}) = \emptyset$ whenever
   $$d_a - (e_{\mathrm{sh}} + 2) > \left\lfloor \log_2 D_k(d_a) \right\rfloor, \qquad D_k(d) := \sum_{j=0}^{k-1} \binom{d}{j}.$$
   In particular, for a full high cell ($e_3 > T_*$, so $e_{\mathrm{sh}} = 0$), every unpunctured subflat $W \subseteq C_T^{\mathrm{deep}}$ of dimension $d_0$ satisfies $W \cap (\Lambda_k \setminus \{0^n\}) = \emptyset$ whenever $2^{d_0 - 4} > D_k(d_0 - 2)$ (or $2^{d_0 - 3} > D_k(d_0 - 1)$ at $\delta = 1$), which holds for all $d_0 \ge 12$ at $k=3$ and all $d_0 \ge 18$ at $k=5$.

3. (**Reed–Muller degree-6 collapse of the norm polynomial**) On any full high cell ($e_{\mathrm{sh}} = 0$), let $g_T^H = \sum_{r=1}^3 c_{l_r}\phi_{l_r}$ and $P_T(x) = \prod_{\sigma \in \mathrm{Gal}(\mathbb{Q}(i)/\mathbb{Q})/\langle\text{conj}\rangle} \sigma(2^{e_1}\tilde{g}_T^H(x)) = (2^{e_1}\operatorname{Re}\tilde{g}_T^H(x))^2 + (2^{e_1}\operatorname{Im}\tilde{g}_T^H(x))^2$. While $P_T$ has global 2-adic tower degree $\le 9$ on $A_T$, on $W_{\mathrm{par}}$ it collapses to $P_T|_{W_{\mathrm{par}}}(x) = (2^{e_1} V_W(x))^2 \in \mathbb{Z}$, where $2^{e_1}V_W(x) = u_1(-1)^{q_1(x)} + u_2(-1)^{q_2(x)} + 2^{-\delta} u_3(-1)^{q_3(x)} (-1)^{L_3(x)}$. Thus every non-zero value of $P_T|_{W_{\mathrm{par}}}$ has 2-adic valuation $2v_2(2^{e_1}V_W(x)) \le 2 s_{\mathbb{R}}(3) = 4$, and the non-zero indicator $P_T^{\ne 0}|_{W_{\mathrm{par}}} \in \mathbb{F}_2[W_{\mathrm{par}}]$ has Reed–Muller degree
   $$\deg_{\mathbb{F}_2}(P_T^{\ne 0}|_{W_{\mathrm{par}}}) \le \begin{cases} 6 & \text{if } \delta = 1, \\ 5 & \text{if } \delta \ge 2, \end{cases}$$
   strictly improving the generic 3-term norm bound $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 9$. Consequently, if $2^{d_0 - 6} > D_k(d_0)$ (for $\delta = 1$) or $2^{d_0 - 5} > D_k(d_0)$ (for $\delta \ge 2$), then $g_T^H|_W \equiv 0$ on $W_{\mathrm{par}}$ and $W \cap (\Lambda_k \setminus \{0^n\}) = \emptyset$.

## Proof Sketch

By `S2401`, on $C_T^{\mathrm{deep}} \cap \Lambda_k$, the two deepest states $l_1, l_2$ have $\lambda_{l_1}(x) \equiv \lambda_{l_2}(x) + b_{12} \pmod 2$. On each subflat $W_a$ where $L_3(x) = \lambda_{l_3}(x) - \lambda_{l_1}(x) \equiv a \pmod 2$, all three phases $\lambda_{l_r}(x) \pmod 2$ are constant, so multiplying by $\zeta_a^{-1} = i^{-\lambda_{l_1}(x_a)}$ reduces all three characters to real signs $(-1)^{q_r(x)}$ with $\deg_{\mathbb{F}_2}(q_r) \le 2$. By `S0047` ($s_{\mathbb{R}}(3) = 2$), the three-term real combination cannot vanish modulo $2^{e_{\mathrm{sh}}+3}$ without vanishing identically, giving $a_{\max}(V_{W_a}) \le e_{\mathrm{sh}} + 2$. Applying `S0052` (Degree-Valuation Capacity Collapse) on $W_a$ yields the capacity threshold in (2), and expanding $2^{e_1}V_W$ on $W_{\mathrm{par}}$ via $(-1)^{L_3(x)} = 1 - 2L_3(x)$ with $\deg(L_3) \le 1$ and $\deg(q_r) \le 2$ bounds the 2-adic digits up to $2^2$ by degree $\le 6$ (at $\delta=1$) and $\le 5$ (at $\delta \ge 2$). Full details in `attacks/round31-argon/26-point-anchored-hyperplane-ov3.md`, Section 1.

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N07.md`, under this card.

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N07.md`): Wrong. Setting is not the route's; deep chain for $\delta_{0^n}$ gives a gap-1 3-cell flat with $f\equiv0$ meeting $\Lambda_k\setminus\{0^n\}$, against (2) and (3). Example E4. |
- 2026-10-30 Refuted, referee N07 example E4: sealed setting fails clauses 2, 3. Successor S4124 carries the corrected uses; attacks/round36-referee/Z5-report.md.
