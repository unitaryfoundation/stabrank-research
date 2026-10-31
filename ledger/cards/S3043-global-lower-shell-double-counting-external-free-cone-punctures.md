---
id: S3043
aliases: [S3043]
kind: theorem
title: "Global Lambda_0, Lambda_1, and Lambda_2 double-counting of external free-cone punctures across origin-containing cells"
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-38
uses: [S0047, S2140, S2560, S2561, S2720, S2721, S2724, S2725, S4130, S4131]
related: [S0023, S0351, S0622, S2149, S2726, S3041, S3044]
proofs: [attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md]
tags: [dicke, lower-shell-double-counting, origin-singularity, weight-1-shell, weight-2-shell, free-cone, round31]
referees: [attacks/round35-repair/referee-R13.md]
statement_sha: 9d173d889e47cc3a
---

## Statement

In the setting of [[S2724]] and [[S2742]], partition $H = H^{(0)} \sqcup H^{(\ne 0)}$ where $H^{(0)} = \{l \in H : 0 \in A_l\}$ and $H^{(\ne 0)} = H^{(1)} \sqcup H^{(\ge 2)}$. Let $t \ge 1$ and $T \in \binom{H^{(0)}}{t}$. Then:

1. **(Exact Global Singularity of $0 \in \Lambda_0$ and $\mathrm{Ov}_{t+1}(H)$ Characterization of $W_w^{\mathrm{ext}}(A_T)$):**
   - At $x = 0 \in \Lambda_0 \setminus \Lambda_k$, the active high set is uniquely $T_H(0) = H^{(0)}$, so $0 \in U_T^H \iff T \subsetneq H^{(0)}$, and every external high flat $l' \in H \setminus T$ containing $0$ lies in $H^{(0)} \setminus T$.
   - For every $w \ge 0$ and every $y \in \mathcal{Q}_0(A_T) \cap \Lambda_w$, $T \subseteq T_H(y)$, so $y \in U_T^H \iff T \subsetneq T_H(y) \iff y \in \mathrm{Ov}_{t+1}(H) \cap \Lambda_w$.
   - Decomposing $U_{\le T_*} \cup U_T^H$ across $L$, $H^{(0)} \setminus T$, and $H^{(\ne 0)}$ gives:
     $$W_1^{\mathrm{ext}}(A_T) \le \big|C_0(A_T) \cap \mathrm{supp}_{\Lambda_1}(U_{\le T_*})\big| + \sum_{l' \in H^{(0)} \setminus T} s_0\big(A_{T \cup \{l'\}}\big) + \sum_{l' \in H^{(1)}} s_1\big(A_{T \cup \{l'\}}\big),$$
     $$W_2^{\mathrm{ext}}(A_T) \le \big|(\mathcal{Q}_0(A_T) \cap \Lambda_2) \cap U_{\le T_*}\big| + \sum_{l' \in H^{(0)} \setminus T} \left(\binom{s_0(A_{T \cup \{l'\}})}{2} + P_{\mathcal{Q}_0(A_T)}(A_{l'})\right) + \sum_{l' \in H^{(\ne 0)}} \Big(s_1(F_{T, l'})\, s_0(F_{T, l'}) + N_2^{\mathrm{odd}}(F_{T, l'})\Big),$$
     where $F_{T, l'} := \mathcal{Q}_0(A_T) \cap A_{l'}$ ($0 \notin F_{T, l'}$) and $P_{\mathcal{Q}_0(A_T)}(A_{l'}) := \sum_{v \ne 0} \binom{|C_0(A_T) \cap C_v(A_{l'})|}{2} \le \frac{1}{2} s_{\max}(A_{l'})\big(s_0(A_T) - s_0(A_{T \cup \{l'\}})\big)$.

2. **(Exact Global $\Lambda_1$ and $\Lambda_2$ Double-Counting Identities Across $T \in \binom{H^{(0)}}{t}$):** Summing the high-web external punctures over all $T \in \binom{H^{(0)}}{t}$ yields:
   $$\sum_{T \in \binom{H^{(0)}}{t}} \Big|\big(\mathcal{Q}_0(A_T) \cap \Lambda_1\big) \cap U_T^H\Big| = \sum_{\substack{i \in [n] \\ |T_H(e_i)| \ge t + 1}} \binom{|T_H^{(0)}(e_i)|}{t} \le (t + 1) \sum_{T' \in \binom{H^{(0)}}{t+1}} s_0(A_{T'}) + \sum_{T' \in \binom{H^{(0)}}{t} \times H^{(1)}} s_1(A_{T'}),$$
   $$\sum_{T \in \binom{H^{(0)}}{t}} \Big|\big(\mathcal{Q}_0(A_T) \cap \Lambda_2\big) \cap U_T^H\Big| = \sum_{\substack{\{i, j\} \in \binom{[n]}{2} \\ |T_H(e_i + e_j)| \ge t + 1}} \binom{|\{l \in H^{(0)} : \{i, j\} \subseteq C_0(A_l)\}|}{t}.$$

3. **(Strict Boundary Exclusion for Deeper Origin-Containing Cones on $C_T^H \cap \Lambda_k^{\mathrm{cone}}(A_T)$):** For every $T \in \binom{H^{(0)}}{t}$ and every $l' \in H^{(0)} \setminus T$, any $k$-subset $S \subseteq C_0(A_{T \cup \{l'\}})$ has $\mathbf{1}_S \in A_{l'}$ and hence $\mathbf{1}_S \notin C_T^H$. Thus every $\mathbf{1}_S \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T)$ satisfies $|S \cap C_0(A_{T \cup \{l'\}})| \le k - 1$, and $A_{l'}$ can puncture $Q_S \cap (\Lambda_1 \cup \Lambda_2)$ only if either $1 \le |S \cap C_0(A_{T \cup \{l'\}})| \le k - 1$ (at most $\binom{s_0(A_T)}{k} - \binom{s_0(A_{T \cup \{l'\}})}{k} - \binom{s_0(A_T) - s_0(A_{T \cup \{l'\}})}{k}$ such $k$-subsets $S$) or $|S \cap C_v(A_{l'})| \ge 2$ for some $v \ne 0$.

## Description

Unifies the lower-shell incidence bounds of [[S2742]]–[[S2743]] with the $\Lambda_0 \cup \Lambda_1$ outside-layer pinning and double-counting identities of [[S2724]]–[[S2725]]. Shows that external high-web punctures of $\mathcal{Q}_0(A_T) \cap \Lambda_w$ lie strictly in $\mathrm{Ov}_{t+1}(H) \cap \Lambda_w$, expresses their global sum across $T \in \binom{H^{(0)}}{t}$ in terms of $(t+1)$-wise cone intersections $s_0(A_{T'})$ and $s_1(A_{T'})$, and proves that deeper origin-containing cones $C_0(A_{T \cup \{l'\}})$ can only puncture active free-cone $k$-subsets $S$ across the strict boundary $1 \le |S \cap C_0(A_{T \cup \{l'\}})| \le k - 1$.

## Evidence

Proved in `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md` Section 4 (Theorem 4.1).

## History

- 2026-10-22 created and proved in Round 31 Wave 3 by Agent 38.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Correct. Every identity, union bound and boundary count re-derived from S2560, S2721, S2725, S2743. |
- 2026-10-30 attacks/round36-referee/Z2-report.md: pure double counting from S2560, S2721, S2725, S2743 (attacks/round37-referee/referee-R13.md); S2420 not invoked; edge dropped.
- 2026-10-30 Route 38 never cites S2540; its $\Lambda_2$ counts come from S2721 and S2743. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 Uses the setting and $W_w^{ext}$ of S2742 and clause 1 of S2743, all standing; re-pointed to S4130, S4131; attacks/round36-referee/Z6-report.md.
