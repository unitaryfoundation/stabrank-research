---
id: S2400
aliases: [S2400]
kind: theorem
title: Residue-field parity vanishing, global odd-leader cell emptiness off U_<=T*, and valuation-stratified Kraft law
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S2240]
assumes: []
concludes: []
related: [S2147, S2241, S2242, S2243, S2244, S2401, S2402, S2403, S2404, S2405]
proofs: [attacks/round31-argon/06-outside-layer-3cell-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N01.md]
superseded_by:
tags: [ambient-vanishing, residue-field-parity, odd-leader-emptiness, 3-cell-emptiness, kraft-sum-rule, round31]
statement_sha: 3c081b28c4868bee
---

## Statement

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, where $\phi_l(x) = \mathbf{1}_{A_l}(x)\tau_l(x)$ with $\tau_l(x) \in \mu_4$, and let $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1+i$ ($R/\varpi R \cong \mathbb{F}_2$). Fix $T_* \ge k$ and an integer cutoff $e_{\mathrm{sh}} \ge 0$, and define $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = \{l \in [M] : \dim A_l > T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -e_{\mathrm{sh}} - 1\}$ as in [[S2240]]. For each nonempty subset $T \subseteq H_{\mathrm{deep}}$, let $e_T := \max_{l \in T}(-v_\varpi(c_l)) \ge e_{\mathrm{sh}} + 1$ be the maximum $\varpi$-adic depth in $T$, and let
$$T_{\max}(T) := \big\{l \in T : -v_\varpi(c_l) = e_T\big\}$$
be the set of deepest active pieces (valuation leaders) in $T$. Then:
1. **(Global Odd-Leader Cell Emptiness Off $U_{\le T_*}$):** Since every unit in $R^\times$ reduces to $1 \in R/\varpi R \cong \mathbb{F}_2$, at every point $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ the ambient congruence $\sum_{l \in T} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$ of [[S2240]](1) implies $\sum_{l \in T_{\max}(T)} (\varpi^{e_T} c_l)\tau_l(x) \equiv |T_{\max}(T)| \equiv 0 \pmod{\varpi}$. Consequently, whenever $|T_{\max}(T)|$ is **odd**, the deep cell $C_T^{\mathrm{deep}}$ is **identically empty** outside $U_{\le T_*}$:
   $$|T_{\max}(T)| \equiv 1 \pmod 2 \implies C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset \quad \text{and} \quad A_T \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\mathrm{deep}}\setminus T} (A_T \cap A_{l'}).$$
2. **(Equi-Valuation Odd Cell Emptiness and Unique-Leader Cell Emptiness):** In particular:
   - For every odd integer $m \ge 1$ (such as $m = 1, 3, 5$) and every $T = \{l_1, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ with equal valuations $v_\varpi(c_{l_1}) = \dots = v_\varpi(c_{l_m})$, we have $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ and $A_T \setminus U_{\le T_*} \subseteq \operatorname{Ov}_{m+1}(H_{\mathrm{deep}})$.
   - For every $m \ge 1$ and every $T \in \binom{H_{\mathrm{deep}}}{m}$ with a unique strictly deepest piece ($|T_{\max}(T)| = 1$), we have $C_T^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$.
3. **(Valuation-Stratified Covering and Kraft Sum Rule):** For each $e \ge e_{\mathrm{sh}} + 1$, let $H_{\ge e} := \{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) \ge e\}$ and $H_{= e} := \{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) = e\}$. Then every $l \in H_{= e}$ satisfies
   $$A_l \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\ge e}\setminus\{l\}} (A_l \cap A_{l'}).$$
   If $l \in H_{\ge e}$ is not contained in any $A_{l'}$ for $l' \in H_{\ge e}\setminus\{l\}$ ($c(l, l') := \operatorname{codim}_{A_l}(A_l \cap A_{l'}) \ge 1$), then $\sum_{l' \in H_{\ge e}\setminus\{l\}} 2^{-c(l, l')} \ge 1 - |L|\cdot 2^{T_* - \dim A_l}$, and $\min_{l' \in H_{\ge e}\setminus\{l\}} c(l, l') \le \lceil\log_2(|H_{\ge e}| - 1)\rceil + 1$ whenever $\dim A_l \ge T_* + \lceil\log_2(2|L|)\rceil$.

## Description

Generalizes the 1-cell emptiness and Kraft covering law of [[S2240]] to arbitrary $m$-cells by exploiting the residue field $R/\varpi R \cong \mathbb{F}_2$. Because every unit $u \in R^\times$ and every fourth root of unity $\tau_l(x) \in \mu_4$ reduces to $1 \pmod{\varpi}$, an odd number of equal-minimum-valuation deep terms can never cancel modulo $\varpi$ (for instance, $|\zeta_1 + \zeta_2 + \zeta_3|^2 \in \{1, 5, 9\}$ is always odd for $\zeta_j \in \mu_4$). This eliminates all equi-valuation odd cells (such as $e_1 = e_2 = e_3$ on 3-cells) and all unique-leader cells ($|T_{\max}(T)| = 1$), and forces every high deep piece $A_l$ to be covered off $U_{\le T_*}$ by pieces of depth at least $-v_\varpi(c_l)$.

## Evidence

Proved in `attacks/round31-argon/06-outside-layer-3cell-protrusion.md` Section 1 (Lemma 1.1, Theorem 1.2).

## History

- 2026-10-22 created in round 31 by agent 06.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N01.md`): Correct. Every clause follows from S2240(1) and $R/\varpi R\cong\mathbb F_2$; Kraft and the codimension bound re-derived by hand. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: attacks/round36-referee/referee-N01.md finds neither invoked in route 06 section 1; S2240 carries both.
