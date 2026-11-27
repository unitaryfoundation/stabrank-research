---
id: S2727
aliases: [S2727]
kind: theorem
status: refereed
priority: high
tags: [Dicke, reed-muller, outside-layer-vanishing, free-subcube, shifted-subcube, venn-cell]
uses: [S0420, S0425, S2142, S2240, S2560, S2720, S2721, S4091, S4092]
related: [S2149, S2568, S2722, S2724, S2726]
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-22
title: "Reed-Muller outside-layer cell zero-vanishing on canonical free subcubes Q_0(A_T) and shifted free-odd subflats Q_1(A_T)"
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round35-repair/referee-R06.md]
statement_sha: 5c83e62e1874131b
---

## Statement

In the setting of [[S2421]] and [[S2422]] on the full high web $H$ ($e_{\mathrm{sh}} = 0$), let $T \subseteq H$ ($1 \le |T| \le \mu_0$) be a flat-closed subset with cell sum $g_T^H(x) := \sum_{l \in T} c_l \tau_l(x)$ on $A_T = \bigcap_{l \in T} A_l$.
1. **(Zero-Vanishing on the Free Coordinate Subcube $Q_0(A_T)$ for $0 \in A_T$):** Suppose $0 \in A_T$ ($T \subseteq H^{(0)}$), let $Q_0 := Q_0(A_T) = \mathbb{F}_2^{C_0(A_T)} \times \{0\} \subseteq A_T$ ($s_0 = s_0(A_T)$), and suppose every $l' \in H \setminus T$ satisfies $\dim(Q_0 \cap A_{l'}) \le d_{\mathrm{sub}}(Q_0) \le s_0 - 1$ (i.e., no $l' \in H^{(0)} \setminus T$ has $C_0(A_T) \subseteq C_0(A_{l'})$). If $s_0 \ge 3|T| + 1$ and
   $$2^{s_0 - 3|T| - 1} > \binom{s_0}{k} + |L| \cdot 2^{\min(T_*,\, s_0)} + |H \setminus T| \cdot 2^{d_{\mathrm{sub}}(Q_0)},$$
   then $g_T^H(x) = 0$ for **all** $x \in Q_0(A_T)$, and consequently
   $$(C_T^H \setminus U_{\le T_*}) \cap Q_0(A_T) \cap \Lambda_k = \emptyset.$$
2. **(Zero-Vanishing on the Shifted Free Subcube $Q_{1, i_*}(A_T)$ for $0 \notin A_T, w_{\min}(A_T) = 1$):** Suppose $0 \notin A_T$ and $i_* \in S_1(A_T) = A_T \cap \Lambda_1$, let $Q_{1, i_*} := e_{i_*} + (\mathbb{F}_2^{C_0(A_T)} \times \{0\}) \subseteq Q_1(A_T) \subseteq A_T$ ($s_0 = s_0(A_T)$), and suppose every $l' \in H \setminus T$ satisfies $\dim(Q_{1, i_*} \cap A_{l'}) \le d_{\mathrm{sub}}(Q_{1, i_*}) \le s_0 - 1$. If $s_0 \ge 3|T| + 1$ and
   $$2^{s_0 - 3|T| - 1} > \binom{s_0}{k - 1} + |L| \cdot 2^{\min(T_*,\, s_0)} + |H \setminus T| \cdot 2^{d_{\mathrm{sub}}(Q_{1, i_*})},$$
   then $g_T^H(x) = 0$ for **all** $x \in Q_{1, i_*}(A_T)$, and consequently
   $$(C_T^H \setminus U_{\le T_*}) \cap Q_{1, i_*}(A_T) \cap \Lambda_k = \emptyset.$$

## Description

Localizes the Reed-Muller outside-layer cell zero-vanishing theorem [[S2422]](2) from the full flat $A_T$ directly to the canonical free coordinate subcube $Q_0(A_T) \subseteq A_T$ (when $0 \in A_T$) and the shifted coordinate subcube $Q_{1, i_*}(A_T) \subseteq Q_1(A_T) \subseteq A_T$ (when $0 \notin A_T$ and $i_* \in S_1(A_T)$). Whenever $Q_0(A_T)$ or $Q_{1, i_*}(A_T)$ is not covered by low-codimension traces from $H \setminus T$, $g_T^H$ vanishes identically on the subcube, completely eliminating the $\binom{s_0(A_T)}{k}$ or $\binom{s_0(A_T)}{k-1}$ contribution to $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ even when $\dim A_T$ is large.

## Evidence

Proved in `attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md` (Section 7, Theorem 7.1).

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 22.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R06.md`): Correct. Support bound plus Reed-Muller distance on $Q_0$, $Q_{1,i_*}$ is valid; degree $\le 3|T|$ comes from the route's own level-set argument, not from S2142(2) as cited. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: only the setting of S2421, S2422 and Reed-Muller distance are used; sealed citations mean S4091, S4092. S2420 never invoked.
