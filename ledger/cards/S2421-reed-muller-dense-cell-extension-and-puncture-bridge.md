---
id: S2421
aliases: [S2421]
kind: theorem
title: Reed-Muller dense-cell extension theorem bridging punctured cells to full flats
status: refuted
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0420, S0425, S2142, S2240, S2420]
assumes: []
concludes: []
related: [S2107, S2108, S2143, S2144, S2161, S2162, S2220, S2221, S4091]
proofs: [attacks/round31-argon/07-repair-s2144-outside-layer-carry.md#thm-21, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4091
tags: [Dicke, reed-muller, venn-cell, punctured-cell, single-flat, smith-exponent]
statement_sha: 236291c56801a904
---

## Statement

Let $t = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ with $c_l \in K = \mathbb{Q}(i)$, $R = \mathbb{Z}_{(2)}[i]$, $\varpi = 1+i$. For any threshold $T_* \ge 0$ and integer cutoff $e_{\mathrm{sh}} \ge 0$, let $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = [M] \setminus L$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, $H_{\mathrm{sh}} = \{l \in H : v_\varpi(c_l) \ge -e_{\mathrm{sh}}\}$, and $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}$. For any non-empty $T \subseteq H_{\mathrm{deep}}$ with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$ of dimension $d = \dim A_T$, boundary union $U_T^{H_{\mathrm{deep}}} = \bigcup_{l \in H_{\mathrm{deep}} \setminus T} (A_T \cap A_l)$, phase rank $\rho_T = \dim_K \operatorname{span}\{\tau_l|_{A_T} : l \in T\} \le |T|$, and linear parity rank $r_\lambda(T) \le \rho_T$, put $g_T^{\mathrm{deep}}(x) := \sum_{l \in T} c_l \tau_l(x)$ on $A_T$. Then:
1. **(Polynomial Indicator of Non-Integrality):** The indicator $P_T^{\mathrm{bad}} : A_T \to \mathbb{F}_2$ defined by $P_T^{\mathrm{bad}}(x) = 1 \iff g_T^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R$ is an $\mathbb{F}_2$-polynomial on $A_T$ of degree $\deg_{\mathbb{F}_2}(P_T^{\mathrm{bad}}) \le 2\rho_T + r_\lambda(T) \le 3\rho_T \le 3|T|$ (and $\le 2\rho_T$ if real up to a common unit) satisfying $\operatorname{supp}(P_T^{\mathrm{bad}}) \subseteq (A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}$.
2. **(Full-Flat Integrality Extension):** Whenever
   $$\big|(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}\big| < 2^{d - (2\rho_T + r_\lambda(T))},$$
   the Reed-Muller minimum distance bound on $A_T \cong \mathbb{F}_2^d$ forces $P_T^{\mathrm{bad}} \equiv 0$ on $A_T$, so
   $$g_T^{\mathrm{deep}}(x) = \sum_{l \in T} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R \qquad \text{for ALL } x \in A_T.$$
3. **(Collapse of Punctured Cell Exponent to Single-Flat Exponent):** Under (2), the punctured cell replacement problem on $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ reduces to the unpunctured single-flat problem on $A_T$: there exist replacement coefficients $(\tilde{c}_{T,l})_{l \in I(T)}$ with $v_\varpi(\tilde{c}_{T,l}) \ge -(e_{\mathrm{sh}} + a_{\max}(V_T))$ matching $g_T^{\mathrm{deep}}$ on all of $A_T$. In particular, if $\{\tau_l|_{A_T}\}_{l \in T}$ are $K$-linearly independent on $A_T$, then $\max_{l \in T}(-v_\varpi(c_l)) \le e_{\mathrm{sh}} + a_{\max}(V_T) \le e_{\mathrm{sh}} + \bar{s}(|T|)$.

## Description

Bridges punctured Venn cells (`S2108` L2) to full affine flats (`S2107` L1) whenever the subflat puncture $(A_T \cap U_{\le T_*}) \cup U_T^{H_{\mathrm{deep}}}$ covers fewer than $2^{\dim A_T - (2\rho_T + r_\lambda(T))}$ points of $A_T$. Because $g_T^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ holds at every point of $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ (both inside and outside $\Lambda_k$, by `S2240(1)`), and the atom-level indicator $P_T^{\mathrm{bad}}$ of $\{g_T^{\mathrm{deep}} \notin \varpi^{-e_{\mathrm{sh}}} R\}$ has degree $\le 2\rho_T + r_\lambda(T) \le 3|T|$ on $A_T$ (`S2142`), any non-zero $P_T^{\mathrm{bad}}$ must have support size at least $2^{\dim A_T - (2\rho_T + r_\lambda(T))}$. When the puncture is smaller than this threshold, $g_T^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$ holds on 100% of $A_T$.

## Evidence

Proved in `attacks/round31-argon/07-repair-s2144-outside-layer-carry.md` (Section 2, Theorem 2.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N02.md`, under this card.

## History

- 2026-10-22 created in round 31 by Agent 07.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N02.md`): Wrong. Clause 3 treats $a_{\max}(V_T)$ as an $L_B$ exponent, but S0100 defines it over $L_S(V_T)$. Example: $c_1=c_2=1/2$ on $1,(-1)^{x_1}$ has $a_{\max}=0$, depth 2. Clauses 1, 2 proved. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: clause 3 reads $a_{\max}$ as an $L_B$ exponent (example in attacks/round36-referee/referee-N02.md); clauses 1, 2 and the corrected clause 3 are S4091.
