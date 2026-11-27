---
id: S2724
aliases: [S2724]
kind: theorem
status: refereed
priority: high
tags: [Dicke, outside-layer-pinning, residue-field-parity, origin-containing, shifted-cone, kraft-sum-rule]
uses: [S2140, S2240, S2400, S2560, S2720, S2721]
related: [S2149, S2401, S2568, S2725, S2726, S2727]
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-22
title: "Outside-layer valuation parity pinning of origin-containing and weight-1 shifted flats on Lambda_0 and Lambda_1"
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round35-repair/referee-R06.md]
statement_sha: 9e9cfa3b976fc750
---

## Statement

In the setting of [[S2240]] and [[S2400]] with $k \ge 2$, partition $H_{\mathrm{deep}} = H_{\mathrm{deep}}^{(0)} \sqcup H_{\mathrm{deep}}^{(1)} \sqcup H_{\mathrm{deep}}^{(\ge 2)}$, where $H_{\mathrm{deep}}^{(0)} := \{l \in H_{\mathrm{deep}} : 0 \in A_l\}$, $H_{\mathrm{deep}}^{(1)} := \{l \in H_{\mathrm{deep}} : 0 \notin A_l,\, w_{\min}(A_l) = 1\}$, and $H_{\mathrm{deep}}^{(\ge 2)} := \{l \in H_{\mathrm{deep}} : 0 \notin A_l,\, w_{\min}(A_l) \ge 2\}$. Then:
1. **(Origin Pinning at $x = 0 \in \Lambda_0 \setminus \Lambda_k$):** The active deep set at $x = 0$ is $T_{\mathrm{deep}}(0) = H_{\mathrm{deep}}^{(0)}$. In the full decomposition, $\sum_{l \in M^{(0)}} c_l \tau_l(0) = 0$. If $0 \notin U_{\le T_*}$ and $H_{\mathrm{deep}}^{(0)} \ne \emptyset$, then $\sum_{l \in H_{\mathrm{deep}}^{(0)}} c_l \tau_l(0) \in \varpi^{-e_{\mathrm{sh}}} R$ and the deepest valuation leader set $T_{\max}(H_{\mathrm{deep}}^{(0)})$ has **even cardinality** $\ge 2$.
2. **(Free-Cone and Shifted-Cone Kraft Sum Rules):** For every $e \ge e_{\mathrm{sh}} + 1$ and every $l \in H_{= e}^{(0)}$, the free coordinate subcube $Q_0(A_l) = \mathbb{F}_2^{C_0(A_l)} \times \{0\} \subseteq A_l$ satisfies
   $$Q_0(A_l) \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\ge e} \setminus \{l\}} \big(Q_0(A_l) \cap A_{l'}\big),$$
   where every origin-avoiding flat $l' \in H_{\ge e}^{(\ne 0)}$ has $c_0(l, l') := \operatorname{codim}_{Q_0(A_l)}(Q_0(A_l) \cap A_{l'}) \ge 1$, and for $l' \in H_{\ge e}^{(0)} \setminus \{l\}$, $c_0(l, l') = 0 \iff C_0(A_l) \subseteq C_0(A_{l'})$. If no $l' \in H_{\ge e}^{(0)} \setminus \{l\}$ satisfies $C_0(A_l) \subseteq C_0(A_{l'})$, then $\sum_{l' \in H_{\ge e} \setminus \{l\}} 2^{-c_0(l, l')} \ge 1 - |L| \cdot 2^{T_* - s_0(A_l)}$, and $\min_{l' \in H_{\ge e} \setminus \{l\}} c_0(l, l') \le \lceil \log_2(|H_{\ge e}| - 1) \rceil + 1$ whenever $s_0(A_l) \ge T_* + \lceil \log_2(2|L|) \rceil$. Analogously, for every $l \in H_{= e}^{(1)}$ and $i_* \in S_1(A_l)$, the shifted subcube $Q_{1, i_*}(A_l) = e_{i_*} + (\mathbb{F}_2^{C_0(A_l)} \times \{0\}) \subseteq Q_1(A_l) \subseteq A_l$ satisfies $Q_{1, i_*}(A_l) \setminus U_{\le T_*} \subseteq \bigcup_{l' \in H_{\ge e} \setminus \{l\}} (Q_{1, i_*}(A_l) \cap A_{l'})$.
3. **(Weight-1 Shell Pinning at $x = e_i \in \Lambda_1 \setminus \Lambda_k$):** For every coordinate $i \in [n]$, the active deep set at $e_i$ is
   $$T_{\mathrm{deep}}(e_i) = \big\{l \in H_{\mathrm{deep}}^{(0)} : i \in C_0(A_l)\big\} \sqcup \big\{l \in H_{\mathrm{deep}}^{(1)} : i \in S_1(A_l)\big\}.$$
   Whenever $e_i \notin U_{\le T_*}$ and $T_{\mathrm{deep}}(e_i) \ne \emptyset$, the valuation leader set $T_{\max}(T_{\mathrm{deep}}(e_i))$ has **even cardinality** $\ge 2$. In particular, on the top valuation shell $H_{\max} = H_{= e_{\max}}$, for every $i \in [n]$ with $e_i \notin U_{\le T_*}$,
   $$\big|\big\{l \in H_{\max}^{(0)} : i \in C_0(A_l)\big\} \sqcup \big\{l \in H_{\max}^{(1)} : i \in S_1(A_l)\big\}\big| \equiv 0 \pmod 2.$$

## Description

Exploits the outside-layer shells $\Lambda_0 = \{0\}$ and $\Lambda_1 = \{e_1, \dots, e_n\}$ ($\Lambda_0 \cup \Lambda_1 \subseteq \mathbb{F}_2^n \setminus \Lambda_k$ for $k \ge 2$) together with the residue-field parity law [[S2400]] to pin the valuation leaders of $H_{\mathrm{deep}}^{(0)}$ at $x = 0$ and the combined incidence of $C_0(A_l)$ ($l \in H_{\mathrm{deep}}^{(0)}$) and $S_1(A_l)$ ($l \in H_{\mathrm{deep}}^{(1)}$) at each $x = e_i$, and restricts the valuation-stratified Kraft covering law to the free subcube $Q_0(A_l)$ and shifted subcube $Q_{1, i_*}(A_l)$.

## Evidence

Proved in `attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md` (Section 5, Theorem 5.1).

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 22.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R06.md`): Minor. Every clause holds from S2240(1), S2400(1),(3); the proof omits the one-line evaluation at $0$, the min-codimension line and the top-shell corollary, all supplied below. |
- 2026-10-30 Every clause is S2240(1), S2400 (R06); route 22 never cites S0052; attacks/round36-referee/Y1-report.md.
