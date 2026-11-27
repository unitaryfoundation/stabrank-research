---
id: S3143
aliases: [S3143]
kind: theorem
title: "Hull zero-support even-swap subflat chain, multi-way hull meet monotonicity, and relative-phase degree-3(m-1) swap-multiplicity pruning"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2142, S2240, S2303, S2420, S2421, S2422, S2545, S2560, S2568, S2620, S2760, S2761, S2762, S2763, S2820, S2821]
related: [S0023, S0045, S0351, S0622, S2149, S3140, S3144, S3145]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
tags: [Dicke, layer-hull, zero-support-even-swap, singleton-pinning, downward-induction, relative-phase]
superseded_by: S3966
statement_sha: 62fcdb64cb23ed23
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($k \ge 2$), fix $T_* \ge 1$, let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H = [M] \setminus L$. Let $T \subseteq H$ be any non-empty subset with $\Omega_T^{(k)} := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, let $A_T = \bigcap_{l \in T} A_l$ have $k$-layer hull $A_T^{(k)} = \mathrm{aff}(A_T \cap \Lambda_k)$, and let $F_*(T) := \mathrm{aff}(\Omega_T^{(k)}) \subseteq A_T^{(k)} \subseteq A_T$ be the active-cell layer hull.

1. **(Multi-Way Hull Meet Monotonicity):** We have
   $$F_*(T) \subseteq A_T^{(k)} \subseteq \bigcap_{l \in T} A_l^{(k)} \subseteq A_T, \qquad V_{\mathrm{var}}\big(F_*(T)\big) \subseteq V_{\mathrm{var}}\big(A_T^{(k)}\big) \subseteq \bigcap_{l \in T} V_{\mathrm{var}}\big(A_l^{(k)}\big),$$
   $$F_1\big(F_*(T)\big) \supseteq F_1\big(A_T^{(k)}\big) \supseteq \bigcup_{l \in T} F_1\big(A_l^{(k)}\big) \implies r_1\big(F_*(T)\big) \ge r_1\big(A_T^{(k)}\big) \ge \Big|\bigcup_{l \in T} F_1\big(A_l^{(k)}\big)\Big|,$$
   and every hull swap class of $F_*(T)$ is contained in a hull swap class of $A_T^{(k)}$, which is contained in $\bigcap_{l \in T} C_{w_l}(A_l^{(k)})$ for some classes $C_{w_l}(A_l^{(k)})$, yielding
   $$s_{\max}\big(F_*(T)\big) \le s_{\max}^{(k)}(A_T) \le \min_{l \in T} s_{\max}^{(k)}(A_l) \le \min_{l \in T} \max\big(s_0(A_l),\; s_{\max}(A_l)\big).$$

2. **(Hull Zero-Support Even-Swap Subflat Inclusion Chain and Singleton Pinning):** For any $x_0 \in \Omega_T^{(k)}$ and $B \in \{F_*(T), A_T^{(k)}\}$, define the hull zero-support even-swap subflat
   $$V_{\mathrm{hull}}^{(0)}(B, x_0) := \bigoplus_{w \in \mathcal{V}_{\mathrm{nz}}(B)} \mathrm{Even}\!\big(C_w(B) \setminus \mathrm{supp}(x_0)\big) \subseteq V_{\mathrm{pair}}(B), \qquad E_{\mathrm{hull}}^{(0)}(B, x_0) := x_0 + V_{\mathrm{hull}}^{(0)}(B, x_0) \subseteq B.$$
   Then:
   - $\dim E_{\mathrm{hull}}^{(0)}(B, x_0) = \sum_{w \in \mathcal{V}_{\mathrm{nz}}(B)} \max(0, s_w(B) - r_w(x_0) - 1) \ge d_{\mathrm{pair}}(B) - (k - r_1(B)) \ge s_{\max}(B) - 1 - (k - r_1(B))$;
   - the zero-support subflats satisfy the exact inclusion chain
     $$E_{\mathrm{hull}}^{(0)}\big(F_*(T), x_0\big) \subseteq E_{\mathrm{hull}}^{(0)}\big(A_T^{(k)}, x_0\big) \subseteq E_{\ker}^{(0)}(A_T, x_0) \subseteq A_T;$$
   - $E_{\mathrm{hull}}^{(0)}(B, x_0) \cap \Lambda_{\le k+1} = \{x_0\}$, and for every $l' \in H \setminus T$ and every proper superset $T' \supsetneq T$ in $H$:
     $$\big(E_{\mathrm{hull}}^{(0)}(B, x_0) \cap A_{l'}\big) \cap \Lambda_k = \big(E_{\mathrm{hull}}^{(0)}(B, x_0) \cap A_{T'}\big) \cap \Lambda_k = \emptyset.$$

3. **(Relative-Phase Degree-$3(|T|-1)$ Splitting Kraft Inequality and Sharpened Swap-Multiplicity Cap):** On $E_0 := E_{\mathrm{hull}}^{(0)}(B, x_0)$ ($d_0 = \dim E_0$), only external pieces in $\mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(B))$ can intersect $E_0$, and by `S2620(1)` the non-vanishing indicator $P_T^{\ne 0}|_{E_0} : E_0 \to \mathbb{F}_2$ has degree $\le 3(|T| - 1)$, forcing
   $$\sum_{\substack{l' \in \mathrm{Split}_H(\mathcal{P}_{\mathrm{nz}}(B)) \\ E_0 \cap A_{l'} \ne \emptyset}} 2^{-\mathrm{codim}_{E_0}(E_0 \cap A_{l'})} \ge \max\!\left(2^{-3(|T|-1)},\; 2^{-12\sqrt{|T|\log_2(2|T|)}}\right) - \frac{1 + |L| \cdot 2^{\min(d_0, T_*)}}{2^{d_0}}.$$
   For any $\mu_0 \ge 1$, define $d_{\mathrm{cut}}^{\mathrm{rel}}(m) := T_* + \frac{3}{2}(\mu_0 - m)(\mu_0 + m - 1) + (\mu_0 - m + 1)(\lceil \log_2 M \rceil + 1)$ ($1 \le m \le \mu_0 + 1$). Whenever every proper superset $T' \supsetneq T$ in $H$ meeting $(E_0 \setminus \{x_0\}) \setminus U_{\le T_*}$ satisfies $\dim(E_0 \cap A_{T'}) \le d_{\mathrm{cut}}^{\mathrm{rel}}(|T| + 1)$, we have $\dim E_0 \le d_{\mathrm{cut}}^{\mathrm{rel}}(|T|) - 1$ with zero binomial side condition, and hence
   $$d_{\mathrm{pair}}\big(F_*(T)\big) \le d_{\mathrm{pair}}^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{rel}}(|T|) + k - r_1 - 1, \qquad s_{\max}\big(F_*(T)\big) \le s_{\max}^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{rel}}(|T|) + k - r_1 = O_{\mu_0, k}(\log(n M)).$$

## Description

Connects the 2-part hull swap decomposition (`S2821`) directly to Agent 24's zero-support singleton pinning (`S2761`–`S2763`) and Agent 17's unconditional relative-phase degree $3(|T|-1)$ bound (`S2620`). Because every hull swap class of $A_T^{(k)}$ lies inside either $C_0(A_T)$ or a single $C_v(A_T)$, the hull zero-support even-swap subflat $E_{\mathrm{hull}}^{(0)}(A_T^{(k)}, x_0)$ is contained in $E_{\ker}^{(0)}(A_T, x_0)$, inherits singleton layer pinning $E_{\mathrm{hull}}^{(0)} \cap \Lambda_k = \{x_0\}$, and bounds $s_{\max}^{(k)}(A_T) \le d_{\mathrm{cut}}^{\mathrm{rel}}(|T|) + k - r_1 = O_{\mu_0, k}(\log(n M))$ without any exponential side condition.

## Evidence

Proved in `attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md` (§4, Theorem 4.1) and verified in `scripts/r31_43_distance4_hull_quotient_check.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R17.md`, under this card.

## History

- 2026-10-22 created in Round 31 Wave 3 by Agent 43.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R17.md`): Wrong. (1), (2), Kraft hold. Cutoff in (3) false at $|T|=\mu_0$: formula omits $3(m-1)$. Explicit $n=18$ decomposition: $\dim E_0=14>12$, $s_{\max}=16>14$. |
- 2026-10-30 attacks/round35-repair/W2-I-report.md: the cutoff omits $3(m-1)$; S3966 has the correct recursion, and the true Kraft display is unused and gets no card.
