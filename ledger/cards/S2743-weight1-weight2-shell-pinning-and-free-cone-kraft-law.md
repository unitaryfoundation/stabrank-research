---
id: S2743
aliases: [S2743]
kind: theorem
title: "Weight-1 and weight-2 outside-layer shell pinning, free-cone subcube Kraft sum rule, and valuation-stratified cone inheritance"
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-23
uses: [S0047, S1640, S2240, S2400, S2540, S2560, S2561, S2568]
related: [S2149, S2742, S2744]
proofs: [attacks/round31-argon/23-lower-weight-shells-pinning.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, weight-1-shell, weight-2-shell, free-cone-inheritance, kraft-sum-rule, round31]
superseded_by: S4131
statement_sha: 96f703bc0414d8d6
---

## Statement

Let $A_l = \{x \in \mathbb{F}_2^n : M_l x = b_l\}$ be affine flats in a Dicke-state decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 3$).
1. **(Exact Weight-1 and Weight-2 Shell Structure of Affine Flats):** For every flat $A_l$,
   $$A_l \cap \Lambda_1 = \begin{cases} \{e_i : i \in C_0(A_l)\} & \text{if } 0 \in A_l \quad (|A_l \cap \Lambda_1| = s_0(A_l)), \\ \{e_i : i \in C_{b_l}(A_l)\} & \text{if } 0 \notin A_l \quad (|A_l \cap \Lambda_1| = s_{b_l}(A_l) \le s_{\max}(A_l)). \end{cases}$$
   For any subset $T \subseteq [M]$ with $0 \in A_T$ and any external flat $A_{l'}$:
   - if $0 \in A_{l'}$, then $(\mathcal{Q}_0(A_T) \cap A_{l'}) \cap \Lambda_1 = \{e_i : i \in C_0(A_{T \cup \{l'\}})\}$ and $(\mathcal{Q}_0(A_T) \cap A_{l'}) \cap \Lambda_2 = \binom{C_0(A_{T \cup \{l'\}})}{2} \sqcup \bigsqcup_{v \ne 0} \binom{C_0(A_T) \cap C_v(A_{l'})}{2}$;
   - if $0 \notin A_{l'}$, then $|(\mathcal{Q}_0(A_T) \cap A_{l'}) \cap \Lambda_1| = |C_0(A_T) \cap C_{b_{l'}}(A_{l'})| \le \min(s_{\max}(A_{l'}),\, s_0(A_T))$.
2. **(Odd-Leader Free-Cone Weight-1 Inheritance and Subcube Kraft Law):** Let $T \subseteq H_{\mathrm{deep}}$ have $0 \in A_T$ and an odd number of valuation leaders $|T_{\max}(T)| \equiv 1 \pmod 2$ at depth $e_T = \max_{l \in T}(-v_\varpi(c_l)) \ge e_{\mathrm{sh}} + 1$. Then:
   - **(Weight-1 Free-Cone Inheritance Inequality):**
     $$s_0(A_T) \le \sum_{\substack{l' \in H_{\ge e_T} \setminus T \\ 0 \in A_{l'}}} s_0(A_{T \cup \{l'\}}) + \sum_{\substack{l' \in H_{\ge e_T} \setminus T \\ 0 \notin A_{l'}}} \min\big(s_{\max}(A_{l'}),\, s_0(A_T)\big) + |L| \cdot T_*.$$
   - **(Free-Cone Subcube Kraft Sum Rule):** For $l' \in H_{\ge e_T} \setminus T$, let $c_0(T; l') := \operatorname{codim}_{\mathcal{Q}_0(A_T)}(\mathcal{Q}_0(A_T) \cap A_{l'})$. Either there exists $l' \in H_{\ge e_T} \setminus T$ with $c_0(T; l') = 0$ (so $0 \in A_{l'}$, $C_0(A_{T \cup \{l'\}}) = C_0(A_T)$, and $\Lambda_k^{\mathrm{cone}}(A_T) = \Lambda_k^{\mathrm{cone}}(A_{T \cup \{l'\}})$), or $c_0(T; l') \ge 1$ for all $l' \in H_{\ge e_T} \setminus T$ and
     $$\sum_{l' \in H_{\ge e_T} \setminus T} 2^{-c_0(T; l')} \ge 1 - |L| \cdot 2^{T_* - s_0(A_T)},$$
     forcing $\min_{l' \in H_{\ge e_T} \setminus T} c_0(T; l') \le \lceil \log_2(|H_{\ge e_T}| - |T|) \rceil + 1$ whenever $s_0(A_T) \ge T_* + \lceil \log_2(2|L|) \rceil$.

## Description

Exploits the identity $A_l \cap \Lambda_1 = \{e_i : i \in C_0(A_l)\}$ for origin-containing flats to show that covering the weight-1 outside-layer shell $\mathcal{Q}_0(A_T) \cap \Lambda_1$ of an odd-leader cell $T$ by deeper origin-containing flats $A_{l'}$ directly transfers free coordinates into $C_0(A_{T \cup \{l'\}})$, while covering the subcube $\mathcal{Q}_0(A_T)$ enforces a valuation-stratified Kraft sum rule directly on the free-cone dimension $s_0(A_T)$.

## Evidence

Proved in `attacks/round31-argon/23-lower-weight-shells-pinning.md` Section 4 (Theorem 4.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N08.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by agent 23.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N08.md`): Wrong. Weight-1 inequality fails: a low flat missing $0$ holds $\dim+1$ weight-1 points, giving $4\le3$ on $\mathbb F_2^5$. The $\log_2$ forcing also fails when $T$ has non-leaders. Kraft sum rule stands. |
- 2026-10-30 Round 36 N08: weight-1 inequality and forcing bound fail by explicit decompositions; corrected in S4131; attacks/round36-referee/Z6-report.md.
