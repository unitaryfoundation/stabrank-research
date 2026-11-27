---
id: S2623
aliases: [S2623]
kind: theorem
title: Direct RREF low-dimension cell cover and valuation-free full-web Boolean Mobius pruning at T0 = 3(mu0-1) + k + aN
status: refuted
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S2420, S2620, S2621, S4031]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S4114]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4114
tags: [Dicke, mobius-pruning, valuation-free, rref-pivot, coherent-pair-vanishing, round31]
statement_sha: 5588891f8479a1e1
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $n \ge k \ge 1$ qubits with **arbitrary complex coefficients** $c_l \in \mathbb{C} \setminus \{0\}$, fix any integer $\mu_0 \ge 1$, and for any threshold $T_* \ge 0$ let $\mathcal{A}_{\mathrm{act}}(H, \mu_0) := \{T \subseteq H : 1 \le |T| \le \mu_0,\ (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset\}$ be the family of layer-active high cells up to multiplicity $\mu_0$. Then:
1. **(Direct RREF Pivot Layer Bound Without Möbius Inversion or `S0052`):**
   Every point of $\Lambda_k \setminus (U_{\le T_*} \cup \operatorname{Ov}_{\mu_0+1}(H))$ lies in $A_T \cap \Lambda_k$ for a unique $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$, so by [[S2420]](1) directly:
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)} D_k(\dim A_T) + \big|(\operatorname{Ov}_{\mu_0+1}(H) \setminus U_{\le T_*}) \cap \Lambda_k\big|.$$
   In particular, if every $T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0)$ satisfies $\dim A_T \le d_{\mathrm{cut}}(|T|)$ as in [[S2622]](2), then
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + \sum_{m=1}^{\mu_0} \big|\{T \in \mathcal{A}_{\mathrm{act}}(H, \mu_0) : |T| = m\}\big| \cdot D_k\big(d_{\mathrm{cut}}(m)\big) + \big|(\operatorname{Ov}_{\mu_0+1}(H) \setminus U_{\le T_*}) \cap \Lambda_k\big|.$$
2. **(Unconditional Valuation-Free Full-Web Boolean Möbius Pruning at $T_0 = 3(\mu_0 - 1) + k + a_N$):**
   Set $a_N := \lceil \log_2 \binom{n}{k} \rceil$ and $T_0 := 3(\mu_0 - 1) + k + a_N$ (or $2(\mu_0 - 1) + k + a_N$ if all high phases are real up to constant scalars). Let $L_{T_0} = \{l \in [M] : \dim A_l \le T_0\}$, $U_{\le T_0} = \bigcup_{l \in L_{T_0}} A_l$, and $H_{> T_0} = [M] \setminus L_{T_0}$. For $T \subseteq H_{> T_0}$ ($1 \le |T| \le \mu_0$), set $\widetilde{B}_T := P_T^{\ne 0}$ if $T \in \mathcal{A}_{\mathrm{act}}(H_{> T_0}, \mu_0)$ and $\widetilde{B}_T := 0$ otherwise, and $\widetilde{\Psi}_{T'} := \sum_{\emptyset \ne T \subseteq T'} \widetilde{B}_T \pmod 2$ on $A_{T'}$ ($\deg_{\mathbb{F}_2} \widetilde{\Psi}_{T'} \le 3(|T'| - 1) \le 3(\mu_0 - 1)$). Let $\mathcal{F}_{\mathrm{lo}}^{\max,*}(H_{> T_0}, \mu_0, T_0)$ be the inclusion-maximal flats in $\{A_{T'} : T' \subseteq H_{> T_0},\ 2 \le |T'| \le \mu_0,\ 0 \le \dim A_{T'} \le T_0,\ \widetilde{\Psi}_{T'} \not\equiv 0\}$. Then for every $E_{\mathrm{ov}} \supseteq \operatorname{Ov}_{\mu_0+1}(H_{> T_0}) \setminus U_{\le T_0}$, putting $U := U_{\le T_0} \cup \bigcup_{F \in \mathcal{F}_{\mathrm{lo}}^{\max,*}} F \cup E_{\mathrm{ov}}$, we have $\Lambda_k \subseteq \operatorname{cl}_k(U)$ and
   $$\binom{n}{k} \le \Big(|L_{T_0}| + \big|\mathcal{F}_{\mathrm{lo}}^{\max,*}(H_{> T_0}, \mu_0, T_0)\big|\Big) D_k\big(3(\mu_0 - 1) + k + a_N\big) + h_{E_{\mathrm{ov}}}(k).$$
3. **(Identical Vanishing of Coherent Pair Möbius Terms $\widetilde{\Psi}_{\{l_1, l_2\}} \equiv 0$):**
   For any pair $\{l_1, l_2\} \subseteq H_{> T_0}$ with $(C_{\{l_1, l_2\}}^{H_{> T_0}} \setminus U_{\le T_0}) \cap \Lambda_k = \emptyset$ (in particular, whenever $c_{l_1}\tau_{l_1} + c_{l_2}\tau_{l_2} \equiv 0$ on $A_{l_1} \cap A_{l_2}$) and $\mathbf{1}_{\{l_1\} \in \mathcal{A}_{\mathrm{act}}} = \mathbf{1}_{\{l_2\} \in \mathcal{A}_{\mathrm{act}}}$ (e.g. whenever $c_{l_1}, c_{l_2} \notin \mu_4$), we have $\widetilde{\Psi}_{\{l_1, l_2\}} \equiv 0$ on $A_{l_1} \cap A_{l_2}$, so $A_{l_1} \cap A_{l_2}$ drops out of $\mathcal{F}_{\mathrm{lo}}^{\max,*}$ completely.

## Description

Sharpens `S2423` in three ways: (1) when all layer-active cells have $\dim A_T \le d_{\mathrm{cut}}(|T|)$, `S2420` bounds the layer coverage directly without `S0047` or `S0052`; (2) using $\widetilde{B}_T = P_T^{\ne 0}$ on layer-active cells and $0$ on layer-empty cells lowers the global pruning threshold from $3\mu_0 + k + a_N$ to $3(\mu_0 - 1) + k + a_N$ over $\mathbb{C}$ with zero 2-adic valuation hypotheses; and (3) every coherent pair with an empty in-layer 2-cell has $\widetilde{\Psi}_{\{l_1, l_2\}} \equiv 0$, contributing zero pairwise flats.

## Evidence

Proved in `attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md` (Section 4, Theorem 4.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N05.md`, under this card.

## History

- 2026-10-22 created in round 31 Wave 2 by Agent 17.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: S2622(2) in the sealed text is notation for the recursion of $d_{\mathrm{cut}}$, now S4031; the proof is a union bound.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N05.md`): Wrong. Every displayed inequality holds, but "unique $T$" fails for $A_T$ (only for cells) and "drops out of $\mathcal F$" fails: the same flat re-enters through another pair. Two explicit examples in Notes. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: Wrong in attacks/round36-referee/referee-N05.md; uniqueness fails for flats and the flat of a coherent pair can re-enter. S4114 keeps every inequality, in cell form.
