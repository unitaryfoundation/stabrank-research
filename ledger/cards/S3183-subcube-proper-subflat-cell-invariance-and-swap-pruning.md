---
id: S3183
aliases: [S3183]
kind: theorem
title: Proper-subflat cell invariance and singleton-pinning swap-dimension pruning on coordinate subcubes
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2142, S2240, S2420, S2421, S2422, S2560, S2562, S2620, S2621, S2622, S2722, S2760, S2761, S2762, S2763, S2882, S2883, S2884, S3181]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-4]
referees: []
tags: [Dicke, coordinate-subcube, singleton-pinning, swap-dimension-pruning, downward-induction, round31]
superseded_by: S3996
statement_sha: 41d232d7fdd32e67
---

## Statement

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}_{[n] \setminus S} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0 > T_* \ge k$) be a coordinate subcube with active high pieces $H(\mathcal{Q}) = F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup H_{\mathrm{prop}}$, where $r := |F_{\mathrm{full}}^H(\mathcal{Q})|$, $H_{\mathrm{prop}} := F_{\mathrm{prop}}^H(\mathcal{Q})$, and $W_{T'} := \bigcap_{l \in T'}(A_l \cap \mathcal{Q})$ for $\emptyset \ne T' \subseteq H_{\mathrm{prop}}$. Then:
1. **(Exact Cell, Flat, Column-Class, and Zero-Support Kernel Invariance Under $F_{\mathrm{full}}^H(\mathcal{Q})$):** For every subset $T' \subseteq H_{\mathrm{prop}}$ ($|T'| \ge 1$), the active high set $T := F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup T'$ has intersection flat $A_T \cap \mathcal{Q} = W_{T'}$, Venn cell $C_T^{H(\mathcal{Q})}(\mathcal{Q}) = C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q})$, and for every $y_0 \in (C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q}) \setminus U_{\le T_*}(\mathcal{Q})) \cap \Lambda_k^{s_0}$, the upward zero-support kernel subflat $E_{\ker}^{(0), \mathcal{Q}}(y_0) \subseteq W_{T'}$ ([[S2761]]) has dimension $\dim E_{\ker}^{(0), \mathcal{Q}}(y_0) \ge s_0^{\mathcal{Q}}(W_{T'}) + d_{\mathrm{pair}}^{\mathcal{Q}}(W_{T'}) - k$ and satisfies
   $$E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap \Lambda_{\le k}^{s_0} = \{y_0\}, \qquad \big(E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap W_{T''}\big) \cap \Lambda_k^{s_0} = \emptyset \quad \forall T'' \supsetneq T' \text{ in } H_{\mathrm{prop}}.$$
2. **(Subcube Downward-Induction Swap-Dimension and Free-Cone Cap via [[S2763]] + [[S2882]] + [[S2883]]):** Fix $\mu_0 \ge 1$. Set $r_{\mathrm{eff}} := 0$ whenever $g_{\mathrm{full}, \mathcal{Q}}^H \equiv 0$ on $\mathcal{Q}$ ([[S3181]](2A)) or when working on $H_{\mathrm{prop}}^{\mathrm{deep}} = F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q})$ under $g_{\mathrm{full}, \mathcal{Q}}^{\mathrm{deep}}(y) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathcal{Q}$ ([[S2883]](1)), and set $r_{\mathrm{eff}} := r$ otherwise. Define for $1 \le m \le \mu_0 + 1$:
   $$d_{\mathrm{cut}}^{\mathrm{SL}}(m; r_{\mathrm{eff}}) := T_* + \sum_{s=m}^{\mu_0} \psi_*(r_{\mathrm{eff}} + s) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 2\big).$$
   For every flat-closed $T' \subseteq H_{\mathrm{prop}}$ ($1 \le |T'| \le \mu_0$) with $(C_{T'}^{H_{\mathrm{prop}}}(\mathcal{Q}) \setminus U_{\le T_*}(\mathcal{Q})) \cap \Lambda_k^{s_0} \ne \emptyset$ whose proper flat-closed supersets $T'' \supsetneq T'$ in $H_{\mathrm{prop}}$ meeting $W_{T'} \setminus U_{\le T_*}(\mathcal{Q})$ satisfy $\dim(E_{\ker}^{(0), \mathcal{Q}}(y_0) \cap W_{T''}) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'| + 1; r_{\mathrm{eff}})$, we have $\dim E_{\ker}^{(0), \mathcal{Q}}(y_0) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) - 1$ and
   $$s_0^{\mathcal{Q}}(W_{T'}) + d_{\mathrm{pair}}^{\mathcal{Q}}(W_{T'}) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k - 1, \qquad s_{\max}^{\mathcal{Q}}(W_{T'}) \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k,$$
   yielding $|W_{T'} \cap \Lambda_k^{s_0}| \le \binom{d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k - 1}{k}\mathbf{1}_{0 \in W_{T'}} + (d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}) + k)\binom{s_0}{k-1}$ by [[S2722]](2) and $|W_{T'} \cap \Lambda_k^{s_0}| = O_{k, \mu_0}((d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}}))^k)$ whenever $\dim W_{T'} \le d_{\mathrm{cut}}^{\mathrm{SL}}(|T'|; r_{\mathrm{eff}})$.

## Description

Transfers [[S2761]]–[[S2763]] to any coordinate subcube $\mathcal{Q} \cong \mathbb{F}_2^{s_0}$: because every full-support piece $l \in F_{\mathrm{full}}^H(\mathcal{Q})$ satisfies $A_l \cap \mathcal{Q} = \mathcal{Q}$, the Venn cells, intersection flats, column classes, and zero-support kernel subflats $E_{\ker}^{(0), \mathcal{Q}}(y_0)$ on $\mathcal{Q}$ are determined purely by the proper subflats $H_{\mathrm{prop}} = F_{\mathrm{prop}}^H(\mathcal{Q})$, and whenever $g_{\mathrm{full}, \mathcal{Q}}^H \equiv 0$ or $g_{\mathrm{full}, \mathcal{Q}}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$ on $\mathcal{Q}$, the effective full-support phase overhead $r_{\mathrm{eff}}$ in the downward induction is zero.

## Evidence

Proved in `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` Section 4 (Theorem 4.1) and verified across 2,509 active $\mathrm{Ov}_3$ cell points in `scripts/r31_45_subcube_self_reduction_check.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R18.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 3 by Agent 45.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Wrong. (1) and the $g_{\mathrm{full}}\equiv0$, $r_{\mathrm{eff}}=r$ cases proved. Deep-web $r_{\mathrm{eff}}=0$ case false: phantom deep pair on $B$, $n=30$, gives $\dim E_{\ker}=27>15$. |
- 2026-10-30 attacks/round35-repair/W2-K-report.md: the deep-web case of $r_{\mathrm{eff}} = 0$ is false ($n = 30$ example) and dropped, with no deep successor; successors S3995, S3996.
