---
id: S2726
aliases: [S2726]
kind: theorem
status: deprecated
priority: high
tags: [dicke, high-deep-locus, 3-overlap, origin-dichotomy, component-collapse, layer-3, layer-5]
uses: [S0047, S0052, S2140, S2240, S2343, S2345, S2346, S2400, S2401, S2560, S2562, S2567, S2720, S2721, S2722, S2724, S2725, S2700, S3828, S3829]
related: [S0023, S0351, S0622, S2149, S2727, S2728]
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-22
title: "Stratified t-wise overlap bound on Ov_mu(H_deep) under the three-part (M^(0), M^(1), M^(>=2)) dichotomy at k = 3 and k = 5"
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
superseded_by: S3829
statement_sha: 45526cbffe9b66ac
---

## Statement

Let $H_{\mathrm{deep}} = H_{\mathrm{deep}}^{(0)} \sqcup H_{\mathrm{deep}}^{(1)} \sqcup H_{\mathrm{deep}}^{(\ge 2)}$ be partitioned as in [[S2724]], let $\mu \ge t \ge 2$, and let $Y \subseteq \mathrm{Ov}_\mu(H_{\mathrm{deep}}) \cap \Lambda_k$ ($k \ge 2$). Partition the non-empty $t$-wise intersection tuples $\binom{H_{\mathrm{deep}}}{t} = \binom{H_{\mathrm{deep}}^{(0)}}{t} \sqcup \mathcal{T}_t^{(1)} \sqcup \mathcal{T}_t^{(\ge 2)}$, where $\mathcal{T}_t^{(1)} := \{T \in \mathcal{T}_t^{(\ne 0)} : S_1(A_T) \ne \emptyset\}$ and $\mathcal{T}_t^{(\ge 2)} := \{T \in \mathcal{T}_t^{(\ne 0)} : S_1(A_T) = \emptyset\}$. Then:
1. **(General-$k$ Stratified Overlap Inequality):** With $c_k = \frac{k-1}{2} + \frac{1}{k}$ and
   $$R_k(A_T) := \min\!\left(\frac{s_{\max}(A_T)}{2}\left(\binom{n}{k-1} - \binom{s_0(A_T)}{k-1}\right),\;\; \big(1 + c_k s_{\max}(A_T)\big)\left(\binom{\dim A_T}{\le k-1} - \binom{s_0(A_T)}{k-1}\right)\right),$$
   we have
   $$\binom{\mu}{t} |Y| \le \sum_{T \in \binom{H_{\mathrm{deep}}^{(0)}}{t}} \binom{s_0(A_T)}{k} + \sum_{T \in \mathcal{T}_t^{(1)}} s_1(A_T)\binom{s_0(A_T)}{k-1} + \sum_{T \in \binom{H_{\mathrm{deep}}}{t}} R_k(A_T),$$
   where $\sum_{T \in \mathcal{T}_t^{(1)}} s_1(A_T)\binom{s_0(A_T)}{k-1} \le \binom{n}{k-1} \sum_{i=1}^n \left(\binom{|T_{\mathrm{deep}}(e_i)|}{t} - \binom{|T_{\mathrm{deep}}^{(0)}(e_i)|}{t}\right)$.
2. **(Exact $k = 3$ Stratified 3-Overlap Decomposition):** At $k = 3$ and $t = 3$ ($\mu \ge 3$):
   $$\begin{aligned}
   \binom{\mu}{3} |Y| &\le \sum_{T \in \binom{H_{\mathrm{deep}}^{(0)}}{3}} \left(\binom{s_0(A_T)}{3} + s_0(A_T) P(A_T) + N_3^{\mathrm{odd}}(A_T)\right) \\
   &\quad + \sum_{T \in \mathcal{T}_3^{(1)}} \left(s_1(A_T)\binom{s_0(A_T)}{2} + \binom{s_1(A_T)}{3} + s_1(A_T)\sum_{v \notin \{0, b_T\}} \binom{s_v(A_T)}{2}\right) \\
   &\quad + \sum_{T \in \mathcal{T}_3^{(1)} \sqcup \mathcal{T}_3^{(\ge 2)}} \big(s_0(A_T) N_2^{\mathrm{odd}}(A_T) + N_3^{\mathrm{odd}}(A_T)\big),
   \end{aligned}$$
   where every term in the final sum over $\mathcal{T}_3^{(1)} \sqcup \mathcal{T}_3^{(\ge 2)}$ satisfies $s_0(A_T) N_2^{\mathrm{odd}}(A_T) + N_3^{\mathrm{odd}}(A_T) \le \frac{3}{8} s_{\max}(A_T)\binom{n}{2}$.
3. **(Application to Component-Collapsed Slicing `S2346`):** At $e_{\mathrm{sh}} = 0$ and $T_* = a_2 - 1 + \lceil 5k/2 \rceil = O(k\log n)$, if the right-hand side of (1) (at $\mu = t = 3$, restricted to triples $T$ meeting $(\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \cap \Lambda_k$) is at most $(1 - \delta)\binom{n}{k}$ for some $\delta > 0$, then by [[S2346]], $\chi(D^n_k) \ge \delta \binom{n}{k} / D_k^{\mathrm{slice}}(T_*) = \Omega_{k,\delta}(n^k / (\log n)^{\lfloor k/2 \rfloor})$.

## Description

Combines [[S2722]], [[S2723]], and [[S2725]] with [[S2567]] and [[S2346]] to stratify the $t$-wise intersection coverage of $\mathrm{Ov}_\mu(H_{\mathrm{deep}}) \cap \Lambda_k$ into pure origin-containing tuples $\binom{H_{\mathrm{deep}}^{(0)}}{t}$, weight-1 anchored origin-avoiding tuples $\mathcal{T}_t^{(1)}$, and weight-$\ge 2$ origin-avoiding tuples $\mathcal{T}_t^{(\ge 2)}$. Only $\binom{H_{\mathrm{deep}}^{(0)}}{t}$ carries the $\binom{s_0(A_T)}{k}$ free-cone term; $\mathcal{T}_t^{(1)}$ is controlled by $\Lambda_1$-incidences; and $\mathcal{T}_t^{(\ge 2)}$ undergoes even-swap annihilation at $k = 3$.

## Evidence

Proved in `attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md` (Section 6, Theorem 6.1).

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 22.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R06.md`): Overclaimed. (2): the $\frac38$ bound uses S2723(3) on $\mathcal{T}_3^{(1)}$, where $s_1 \ge 1$. (3): S2346 needs $k \ge 3$ and a rank-attaining decomposition; the card has neither. |
- 2026-10-30 attacks/round35-repair/W2-C-report.md: Overclaimed (R06); successors S3829, S3830, S3831, last sentence of clause 2 is S3828; S2723 edge re-pointed to what those successors carry.
