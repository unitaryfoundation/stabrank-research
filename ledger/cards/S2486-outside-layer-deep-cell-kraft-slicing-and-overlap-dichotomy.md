---
id: S2486
aliases: [S2486]
kind: theorem
title: Outside-layer deep-cell Kraft slicing and low-codimension overlap dichotomy
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S2140, S2240, S2480, S2481, S3805, S3806]
assumes: []
concludes: []
related: [S2108, S2149, S2241, S2242, S2243, S2244, S2487]
proofs: [attacks/round31-argon/10-punctured-cell-l2-kraft.md]
referees: [attacks/round35-repair/referee-R03.md]
superseded_by:
tags: [outside-layer, deep-cells, kraft-slicing, overlap-dichotomy, protrusion, round31]
statement_sha: f034773994c6db07
---

## Statement

In the setting of `S2240`, let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, with dimension cutoff $T_* \ge k$, $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = \{l \in [M] : \dim A_l > T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, $\varpi$-adic cutoff $e_{\mathrm{sh}} \ge 0$, $H_{\mathrm{sh}} = \{l \in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}$, and $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}$ ($M_{\mathrm{deep}} = |H_{\mathrm{deep}}|$). Let $\emptyset \ne T \subseteq H_{\mathrm{deep}}$ be a realised deep cell off $U_{\le T_*}$ ($\Omega_T^{\mathrm{deep}, *} := C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$), with deep punctures $B_l = A_T \cap A_l \subsetneq A_T$ ($l \in H_{\mathrm{deep}} \setminus T$) of codimension $c_l = \mathrm{codim}_{A_T}(B_l) \ge 1$ and low-dimension punctures $D_m = A_T \cap A_m$ ($m \in L$, $\dim D_m \le T_*$). Fix $d_0 \ge k + 1$, $k_0 \ge 0$, and $c_* := d_0 + k_0 + \lceil\log_2(2 M_{\mathrm{deep}})\rceil$. Partition $\{l \in H_{\mathrm{deep}} \setminus T : B_l \ne \emptyset\} = S_{\mathrm{low}}(T) \sqcup S_{\mathrm{high}}(T)$ into $S_{\mathrm{low}}(T) = \{l : 1 \le c_l \le c_*\}$ and $S_{\mathrm{high}}(T) = \{l : c_l > c_*\}$, and let $F = \bigcap_{l \in S_{\mathrm{low}}(T)} \widetilde{H}_l \ni x_*$ ($x_* \in \Omega_T^{\mathrm{deep}, *}$) have codimension $r_{\mathrm{low}}(T) = \mathrm{codim}_{A_T}(F) \le k_{\mathrm{low}}(T) := |S_{\mathrm{low}}(T)|$. Suppose $\dim A_T \ge T_* + d_0 + k_0 + \lceil\log_2(2|L| + 1)\rceil$. Then:
1. **(Branch A — Bounded Low-Codimension Cut Rank $r_{\mathrm{low}}(T) \le k_0$):** If $r_{\mathrm{low}}(T) \le k_0$, then every $d_0$-dimensional subspace $U \le \mathrm{dir}(F)$ admits an unpunctured $d_0$-dimensional affine flat $W = x_0 + U \subseteq F \cap \Omega_T^{\mathrm{deep}, *} \subseteq C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ on which $\varpi^{e_{\mathrm{sh}}} g_T^{\mathrm{deep}}|_W = \sum_{j \in T} (\varpi^{e_{\mathrm{sh}}} c_j)\tau_j|_W \in L_{V_W}$ is globally integral with zero puncture overhead and $|W \setminus \Lambda_k| \ge 2^{d_0} - \binom{d_0}{\le k} > 0$.
2. **(Branch B — Large Low-Codimension Puncture Weight $\sum_{l \in S_{\mathrm{low}}(T)} 2^{-c_l} > \mu_0 - |T|$):** For any $\mu_0 \ge |T|$, if $\sum_{l \in S_{\mathrm{low}}(T)} 2^{-c_l} > \mu_0 - |T|$ (in particular, whenever $k_{\mathrm{low}}(T) > (\mu_0 - |T|) 2^{c_*}$), then the higher-multiplicity deep overlap locus $\mathrm{Ov}_{\mu_0 + 1}(H_{\mathrm{deep}}) = \{x \in \mathbb{F}_2^n : |T_{\mathrm{deep}}(x)| \ge \mu_0 + 1\}$ satisfies
   $$\big|A_T \cap \mathrm{Ov}_{\mu_0 + 1}(H_{\mathrm{deep}})\big| \ge \frac{\sum_{l \in S_{\mathrm{low}}(T)} 2^{-c_l} - (\mu_0 - |T|)}{k_{\mathrm{low}}(T) - (\mu_0 - |T|)} \, 2^{\dim A_T},$$
   $$\big|(A_T \setminus (\Lambda_k \cup U_{\le T_*})) \cap \mathrm{Ov}_{\mu_0 + 1}(H_{\mathrm{deep}})\big| \ge \big|A_T \cap \mathrm{Ov}_{\mu_0 + 1}(H_{\mathrm{deep}})\big| - \binom{\dim A_T}{\le k} - |L|\, 2^{T_*}.$$

## Description

Synthesizes the Ambient Congruence Law `S2240` ($t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$) with Mixed Low/High-Codimension Kraft Slicing (`S2483`). Because every low-dimension flat $A_m$ ($m \in L$) has codimension $\ge \dim A_T - T_*$ in $A_T$, both $L$ and $S_{\mathrm{high}}(T)$ lie in the Kraft subcritical regime inside $A_T$. Consequently, on any high-dimensional deep cell $T \subseteq H_{\mathrm{deep}}$, either the low-codimension punctures $S_{\mathrm{low}}(T)$ are eliminated by a coset $F$ of codimension $\le k_0$ — producing an unpunctured $d_0$-flat $W \subseteq C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ with zero puncture overhead and exponential outside-layer protrusion — or a large number of low-codimension punctures $k_{\mathrm{low}}(T) > (\mu_0 - |T|) 2^{c_*}$ forces a positive fraction of $A_T$ (and of $A_T \setminus \Lambda_k$) into the higher-multiplicity overlap locus $\mathrm{Ov}_{\mu_0 + 1}(H_{\mathrm{deep}})$.

## Evidence

- Proved in `attacks/round31-argon/10-punctured-cell-l2-kraft.md` Section 5.1 (Theorem 5.1).

## History

- 2026-10-22: Created in Round 31 (Branch `argon`) by Agent 10.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R03.md`): Minor. Both branches verified. The count $|W\cap\Lambda_k|\le\binom{d_0}{\le k}$ is not in `S2140` as cited; one-line pivot proof. `S2484`, `S2481` are not invoked and should leave `uses`. |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: proof invokes neither S2484 nor S2481 (R03); slice $F$, then $\mathrm{codim}_F\ge c_l-r$ for meeting punctures; S2480(2) is already in uses.
- 2026-10-30 Route 10 never cites it; both branches are Kraft counts on S2240; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
