---
id: S2405
aliases: [S2405]
kind: theorem
title: Unconditional 2-adic pair+triple web reduction and layer slicing at mu_0 = 3 and mu_0 = 4 off U_<=T*
status: deprecated
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0052, S0425, S0623, S2100, S2102, S2122, S2240, S2243, S2260, S2400, S4080]
assumes: []
concludes: []
related: [S0023, S0622, S1908, S2144, S2148, S2149, S2150, S2261, S2263, S2403, S2404, S4082]
proofs: [attacks/round31-argon/06-outside-layer-3cell-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4082
tags: [triple-web-reduction, 2-adic-truncation, mu0-3, mu0-4, unconditional-repair, layer-slicing, round31]
statement_sha: 74e15c1b2af0776c
---

## Statement

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$, fix $e_{\mathrm{sh}} = 2$, and for $T_* \ge k$ set $U_{\le T_*} = \bigcup_{\dim A_l \le T_*} A_l$, $H_{\mathrm{sh}} = \{l \in H : v_\varpi(c_l) \ge -2\}$, and $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -3\}$. Let $\mathcal{T}_{2+1}(H_{\mathrm{deep}}) \subseteq \binom{H_{\mathrm{deep}}}{3}$ be the set of triples $T = \{l_1, l_2, l_3\}$ satisfying the strict $2+1$ valuation hierarchy $e_1 = e_2 > e_3$ ($e_j = -v_\varpi(c_{l_j})$). Then:
1. **(Unconditional Pair+Triple Web Reduction and Layer Slicing at $\mu_0 = 3$):**
   - **(a) Depth-$4$ Affine-Phase Triple Web:** Splitting each $A_T$ ($T \in \mathcal{T}_{2+1}(H_{\mathrm{deep}})$) into its $2^{\tilde{r}_\lambda(T)} \le 4$ relative affine-phase subflats $A_{T, \bar{a}}$ where all phase ratios are real ($s_{\mathbb{R}}(3) = 2$ by [[S2100]], [[S2260]]), two-stage Boolean Moebius inversion on $\binom{H_{\mathrm{deep}}}{2} \cup \mathcal{T}_{2+1}(H_{\mathrm{deep}})$ yields a stabilizer web $\widetilde{G}_{H, 3}^{\mathrm{acell}}$ of **$\varpi$-adic depth $\mu_R \le 4$** ($v_2$-depth $\le 2$) matching $\mathbf{1}_{\Lambda_k}$ identically on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}))$. Setting $T_* := a_N + \lceil 7k/2 \rceil$, for **every** cover $E_{\mathrm{ov}, 4} \supseteq \operatorname{Ov}_4(H_{\mathrm{deep}}) \setminus U_{\le T_*}$:
     $$\binom{n}{k} \le \Big(M + \binom{|H_{\mathrm{deep}}|}{2} + 4\,|\mathcal{T}_{2+1}(H_{\mathrm{deep}})|\Big) D_k\big(a_N + \lceil 7k/2 \rceil\big) + h_{E_{\mathrm{ov}, 4}}(k) + D_{k-1}(n).$$
   - **(b) Depth-$5$ Unsplit Triple Web:** Without splitting $A_T$, since $s(3) \le 3$ ([[S2100]]), there exists a stabilizer web $\widetilde{G}_{H, 3}^{\mathrm{cell}}$ of $\varpi$-adic depth $\mu_R \le 5$ supported on $\{A_l\}_{l \in H_{\mathrm{sh}}} \cup \{A_P\}_{P \in \binom{H_{\mathrm{deep}}}{2}} \cup \{A_T\}_{T \in \mathcal{T}_{2+1}(H_{\mathrm{deep}})}$ matching $\mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}}))$, giving at $T_* := a_N + 4k$:
     $$\binom{n}{k} \le \Big(M + \binom{|H_{\mathrm{deep}}|}{2} + |\mathcal{T}_{2+1}(H_{\mathrm{deep}})|\Big) D_k(a_N + 4k) + h_{E_{\mathrm{ov}, 4}}(k) + D_{k-1}(n).$$
2. **(Unconditional $\mu_0 = 4$ Web Reduction and Layer Slicing):** Since $s_{\mathbb{R}}(4) = 4$ ([[S0425]], [[S2260]]), splitting each active $T \in \binom{H_{\mathrm{deep}}}{3} \cup \binom{H_{\mathrm{deep}}}{4}$ with $|T_{\max}(T)| \in \{2, 4\}$ into its $\le 2^{|T|-1}$ relative affine-phase subflats yields a stabilizer web $\widetilde{G}_{H, 4}^{\mathrm{acell}}$ of $\varpi$-adic depth $\mu_R \le 6$ matching $\mathbf{1}_{\Lambda_k}$ identically on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_5(H_{\mathrm{deep}}))$. Setting $T_* := a_N + \lceil 9k/2 \rceil$, for **every** cover $E_{\mathrm{ov}, 5} \supseteq \operatorname{Ov}_5(H_{\mathrm{deep}}) \setminus U_{\le T_*}$:
   $$\binom{n}{k} \le \Big(M + \binom{|H_{\mathrm{deep}}|}{2} + 4\binom{|H_{\mathrm{deep}}|}{3} + 8\binom{|H_{\mathrm{deep}}|}{4}\Big) D_k\big(a_N + \lceil 9k/2 \rceil\big) + h_{E_{\mathrm{ov}, 5}}(k) + D_{k-1}(n).$$
3. **(Unconditional Certification of [[S2150]] at $\mu_0 = 3, 4$ Off $U_{\le T_*}$):** If [[S2149]] holds at $\mu_0 = 3$ ($k \ge 7$) or $\mu_0 = 4$ ($k \ge 9$) with $E_{\mathrm{low}} = U_{\le T_*}$ (so $h_{\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k) \le (1-\delta)\binom{n}{k}$), then (1)–(2) unconditionally imply $\chi(D^n_k) \ge \Omega_k((n/\log n)^{k/\mu_0}) = \omega(n^{2+\epsilon})$ ([[S0622]] and [[S0023]]).

## Description

Extends the unconditional 2-adic pair-web reduction and layer-slicing theorems [[S2243]] and [[S2244]] from $\mu_0 = 2$ to $\mu_0 = 3$ and $\mu_0 = 4$, completely bypassing [[S1908]] and the downward-induction gap in [[S2144]](3). Because 1-cells are empty off $U_{\le T_*}$ ([[S2240]](2)) and only $2+1$ triples have non-empty 3-cells off $U_{\le T_*}$ ([[S2401]]), two-stage Moebius replacement on pairs and $2+1$ triples with relative affine-phase splitting (where $s_{\mathbb{R}}(3) = 2$ by [[S2260]]) achieves the exact same $\varpi$-adic depth $\mu_R \le 4$ and dimension threshold $T_* = a_N + \lceil 7k/2 \rceil$ at $\mu_0 = 3$ as at $\mu_0 = 2$.

## Evidence

Proved in `attacks/round31-argon/06-outside-layer-3cell-protrusion.md` Section 6 (Theorem 6.1).

## History

- 2026-10-22 created in round 31 by agent 06.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: S2244 is the template only; the proof applies S0052 itself. Read $a_N=\lceil\log_2\binom nk\rceil$: the route's $M$-based $a_N$ has the S2244 gap. Clause 3 assumes the Hilbert form.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N01.md`): Gap. Web identities proved. $a_N$ is undefined in the card; the proof's $M$-based value is below S0052's threshold $\log_2\binom nk$. Clause 3's "so" needs a Hilbert bound that S2149 does not give. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: Gap in attacks/round36-referee/referee-N01.md repaired in S4082: $a_N$ is the layer size, and the Hilbert bound is the hypothesis of the conditional.
