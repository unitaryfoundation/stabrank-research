---
id: S2422
aliases: [S2422]
kind: theorem
title: Downward-induction high-flat carry pruning and outside-layer cell vanishing repairing S2144(3)
status: deprecated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0420, S0425, S2142, S2240, S2420, S2421]
assumes: []
concludes: []
related: [S2143, S2144, S2145, S2241, S2242, S4092]
proofs: [attacks/round31-argon/07-repair-s2144-outside-layer-carry.md#thm-31, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4092
tags: [Dicke, downward-induction, carry-pruning, outside-layer-vanishing, reed-muller, venn-cell]
statement_sha: 6c1ba5b0866bbed4
---

## Statement

In the setting of `S2421`, let $\mu_0 \ge 1$ and suppose $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*} = \emptyset$ (or after absorbing any low-dimension flat cover of $\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ into $U_{\le T_*}$). Define for $1 \le m \le \mu_0 + 1$:
$$d_{\mathrm{cut}}(m) := T_* + \frac{3}{2}(\mu_0 - m + 1)(\mu_0 + m) + (\mu_0 - m + 1)\big(\lceil \log_2 M \rceil + 1\big).$$
Then:
1. **(Downward-Induction Carry Pruning on $H_{\mathrm{deep}}$):** For any flat-closed subset $T \subseteq H_{\mathrm{deep}}$ ($1 \le |T| \le \mu_0$) whose proper flat-closed supersets $T' \supsetneq T$ satisfy $\dim A_{T'} \le d_{\mathrm{cut}}(|T|+1)$, if $\dim A_T > d_{\mathrm{cut}}(|T|)$, then $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for **all** $x \in A_T$. In particular, if $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -(e_{\mathrm{sh}} + \bar{s}(\mu_0) + 1)\}$ and every nonempty intersection flat $A_T$ ($T \subseteq H_{\mathrm{deep}}$, $|T| \le \mu_0$) has $K$-linearly independent restricted phases $\{\tau_l|_{A_T}\}_{l \in T}$, then by downward induction from $m = \mu_0$ down to $m = 1$, **every** nonempty intersection flat $A_T$ ($1 \le |T| \le \mu_0$) satisfies $\dim A_T \le d_{\mathrm{cut}}(|T|)$.
2. **(Downward-Induction Full-Web Outside-Layer Vanishing on $H$):** Let $T \subseteq H$ ($1 \le |T| \le \mu_0$) be a flat-closed subset of the full high web $H$ ($e_{\mathrm{sh}} = 0$) such that every proper flat-closed superset $T' \supsetneq T$ meeting $A_T \setminus U_{\le T_*}$ has $\dim A_{T'} \le d_{\mathrm{cut}}(|T|+1)$. If $d = \dim A_T \ge d_{\mathrm{cut}}(|T|+1) + 3|T| + \lceil \log_2 M \rceil + 2$ and $2^{d - 3|T| - 1} > D_k(d)$, then the cell polynomials $B_T, P_T^{\ne 0} : A_T \to \mathbb{F}_2$ (`S2142`) vanish identically on $A_T$, forcing
   $$g_T^H(x) = \sum_{l \in T} c_l \tau_l(x) = 0 \quad \forall x \in A_T \qquad \text{and} \qquad (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset.$$

## Description

Repairs the downward-induction gap in `S2144(3)` identified in `29-referee-24-layer-protrusion.md` §1.5. Instead of claiming that deeper subflats $A_{T'}$ ($T' \supsetneq T$) lie in $\operatorname{cl}_k(U_{\le d_{\mathrm{cut}}}) \subseteq \Lambda_k$ (which failed on outside-layer points $A_{T'} \setminus \Lambda_k$), downward induction directly bounds the flat dimension $\dim A_{T'} \le d_{\mathrm{cut}}(|T|+1)$. Consequently, the entire boundary union $U_T^{H_{\mathrm{deep}}} \subseteq A_T$ has cardinality $< M \cdot 2^{d_{\mathrm{cut}}(|T|+1)}$, and combining the universal RREF pivot bound $|A_T \cap \Lambda_k| \le D_k(\dim A_T)$ (`S2420`) with the Reed-Muller minimum distance bound (`S2421`) forces $P_T^{\mathrm{bad}} \equiv 0$ (and $B_T \equiv P_T^{\ne 0} \equiv 0$ for the full web) on 100% of $A_T$.

## Evidence

Proved in `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md` (Section 3, Theorem 3.1).

## History

- 2026-10-22 created in round 31 by Agent 07.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N02.md`): Gap. The "in particular" of clause 1 rests on S2421(3) and undefined $\bar s$. Smith repair needs $\bar s\ge s$ ($s(4)=5$); under S2148's $\bar s$ the clause is false. All else proved. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: Gap in attacks/round36-referee/referee-N02.md, the in-particular rests on false S2421(3) and undefined $\bar s$; corrected in S4092 with the same clause numbers.
