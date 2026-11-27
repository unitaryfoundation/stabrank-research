---
id: S2920
aliases: [S2920]
kind: lemma
title: Valuation-free degree-3(|T|-1) bound for non-vanishing and non-integrality cell indicators
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0420, S2142]
assumes: []
concludes: []
related: [S2149]
proofs: [attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-1]
referees: [attacks/round35-repair/referee-R07.md]
superseded_by:
tags: [Dicke, cell-polynomial, relative-phase, reed-muller, degree-bound, round31-wave2]
statement_sha: ca950f1784863177
---

## Statement

Let $A_T \cong \mathbb{F}_2^d$ be an affine flat of dimension $d \ge 1$, let $T = \{l_1, \dots, l_m\}$ ($m = |T| \ge 1$) index a tuple of $\mu_4$-quadratic stabilizer phases $\tau_l(x) = \omega_l i^{\lambda_l(x)}(-1)^{q_l(x)}$ on $A_T$ ($\omega_l \in \mu_4$, $\deg_{\mathbb{F}_2}(\lambda_l) \le 1$, $\deg_{\mathbb{F}_2}(q_l) \le 2$), and let $(c_l)_{l \in T} \in \mathbb{C}^T$ be arbitrary complex coefficients (with no $2$-adic valuation or integrality hypotheses). Set $g_T(x) := \sum_{l \in T} c_l \tau_l(x)$. Then:
1. **(Group Closure of $\mu_4$-Quadratic Phases and Relative-Phase Factorization):** For each $j \in \{2, \dots, m\}$, the relative phase $\psi_j(x) := \bar{\tau}_{l_1}(x)\tau_{l_j}(x)$ is a $\mu_4$-quadratic phase on $A_T$:
   $$\psi_j(x) = (\bar{\omega}_{l_1}\omega_{l_j}) \, i^{\lambda_{1j}(x)} (-1)^{q_{1j}(x)},$$
   where $\lambda_{1j}(x) := \lambda_{l_1}(x) \oplus \lambda_{l_j}(x)$ has $\mathbb{F}_2$-degree $\le 1$ and $q_{1j}(x) := q_{l_1}(x) \oplus q_{l_j}(x) \oplus \lambda_{l_1}(x)\lambda_{1j}(x)$ has $\mathbb{F}_2$-degree $\le 2$.
2. **(Strengthened Degree-$3(|T|-1)$ Bound for Non-Vanishing and Non-Integrality Indicators):** Let $\tilde{V}_T := \operatorname{span}_{\mathbb{C}}\{\psi_2, \dots, \psi_m\}$ have dimension $\tilde{\rho}_T \le m - 1 = |T| - 1$, and choose a spanning subset $\tilde{I}(T) \subseteq \{2, \dots, m\}$ of size $\tilde{\rho}_T$ with $\tilde{r}_\lambda(T) := \dim_{\mathbb{F}_2}\operatorname{span}\{\lambda_{1j} - \lambda_{1j}(0) : j \in \tilde{I}(T)\} \le \tilde{\rho}_T$. Then the exact non-vanishing indicator $P_T(x) := \mathbf{1}_{g_T(x) \ne 0} : A_T \to \mathbb{F}_2$ and (for $c_l \in \mathbb{Q}(i)$ and any $e_{\mathrm{sh}} \in \mathbb{Z}$) the non-integrality carry indicator $P_T^{\mathrm{bad}}(x) := \mathbf{1}_{g_T(x) \notin \varpi^{-e_{\mathrm{sh}}} R} : A_T \to \mathbb{F}_2$ satisfy
   $$\deg_{\mathbb{F}_2}(P_T) \le 2\tilde{\rho}_T + \tilde{r}_\lambda(T) \le 3\tilde{\rho}_T \le 3\big(|T| - 1\big) \le 3|T|,$$
   $$\deg_{\mathbb{F}_2}(P_T^{\mathrm{bad}}) \le 2\tilde{\rho}_T + \tilde{r}_\lambda(T) \le 3\tilde{\rho}_T \le 3\big(|T| - 1\big) \le 3|T|,$$
   completely independently of the valuation depths $e_l = -v_\varpi(c_l)$.
3. **(Full-Atom Degree-$3|T|$ Bound for Target-Value Indicators):** For any target value $c_0 \in \mathbb{C}$, the level-set indicator $B_{T, c_0}(x) := \mathbf{1}_{g_T(x) = c_0} : A_T \to \mathbb{F}_2$ satisfies $\deg_{\mathbb{F}_2}(B_{T, c_0}) \le \min(2\rho_T + r_\lambda(T), d) \le \min(3|T|, d)$.

## Description

Proves that the $\mathbb{F}_2$-polynomial degree bound $\le 3|T|$ of [[S2142]] and [[S2421]]–[[S2422]] for the exact non-vanishing indicator $P_T(x) = \mathbf{1}_{g_T(x) \ne 0}$ and the non-integrality indicator $P_T^{\mathrm{bad}}(x) = \mathbf{1}_{g_T(x) \notin \varpi^{-e_{\mathrm{sh}}} R}$ requires **zero** valuation or integrality assumptions on the coefficients $c_l$ (because $A_T$ is partitioned into disjoint joint phase atoms on which $g_T$ is constant, so the indicator of any subset of complex values is a sum modulo $2$ of atom indicators). Moreover, because $\tau_{l_1}(x) \in \mu_4 \subseteq R^\times$ is a unit at every $x \in A_T$, dividing $g_T(x)$ by $\tau_{l_1}(x)$ reduces both $P_T$ and $P_T^{\mathrm{bad}}$ to functions of only $|T|-1$ relative $\mu_4$-quadratic phases $\psi_j = \bar{\tau}_{l_1}\tau_{l_j}$ ($2 \le j \le |T|$), sharpening the degree bound from $3|T|$ to $3(|T|-1)$.

## Evidence

Proved in `attacks/round31-argon/32-computational-wave2-dicke-ov3.md` (Section 1.1, Lemma 1.1) and verified computationally in `scripts/round31_wave2_dicke_ov3.py` (Experiment 1).

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 32.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R07.md`): Correct. Relative-phase factorization, atom-degree count and atom partition checked; $\rho_T,r_\lambda$ from S2142 carry to $\mathbb{C}$ coefficients. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 32 Lemma 1.1 cites neither S2421 nor S2422, and the Description only compares with them; edges dropped.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
