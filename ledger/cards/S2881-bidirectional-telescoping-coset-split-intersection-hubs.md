---
id: S2881
aliases: [S2881]
kind: theorem
title: Bidirectional telescoping coset split on intersection hubs - outer tuple annihilation and inner full-support collapse
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0543, S2242, S2342, S2360]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S2880]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-2, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, telescoping-coset, intersection-hub, full-support-collapse, zero-dilution, round31]
superseded_by: S4160
statement_sha: 434ed111a2563062
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$, let $F \subseteq \mathbb{F}_2^n$ be an affine flat, and let $A_* \subsetneq F$ be a proper affine subflat of relative codimension $m := \mathrm{codim}_F(A_*) = \dim F - \dim A_* \ge 1$ defined inside $F$ by $m$ independent affine-linear equations $u_1 \cdot x = b_1, \dots, u_m \cdot x = b_m$. Let $F_j := \{x \in F : u_1 \cdot x = b_1, \dots, u_{j-1} \cdot x = b_{j-1},\, u_j \cdot x = b_j \oplus 1\}$ ($1 \le j \le m$) be the telescoping outer coset flats ([[S0543]], [[S2360]](1)), and set $F_{\mathrm{full}}(A_*) := \{l \in [M] : A_* \subseteq A_l\}$ and $S_{\mathrm{in}}(A_*) := \{l \in [M] : \emptyset \ne A_l \cap F \subsetneq A_*\}$. Then:
1. **(Exact Disjoint Partition and Zero-Dilution Layer Additive Split):** $F = A_* \sqcup \bigsqcup_{j=1}^m F_j$ is a disjoint affine flat partition with $\dim F_j = \dim F - j$,
   $$|F \cap \Lambda_k| = |A_* \cap \Lambda_k| + \sum_{j=1}^m |F_j \cap \Lambda_k|,$$
   and restricting the decomposition to $A_*$ and to each $F_j$ preserves all coefficients $c_l$ with zero 2-adic valuation loss ([[S2363]](1)).
2. **(Outer Coset Branches $F_1, \dots, F_m$ — Hub Disjointness and Contained-Piece Annihilation):** For every $j \in \{1, \dots, m\}$, every piece $l \in S_{\mathrm{in}}(A_*)$ (and any $l \in F_{\mathrm{full}}(A_*)$ with $A_l \cap F = A_*$) satisfies $A_l \cap F_j = \emptyset$, and for **every** tuple $T \subseteq F_{\mathrm{full}}(A_*)$ with $\bigcap_{l \in T}(A_l \cap F) \subseteq A_*$, the restricted supports $\{A_l \cap F_j\}_{l \in T}$ have **empty common intersection on $F_j$**:
   $$\bigcap_{l \in T} (A_l \cap F_j) \subseteq A_* \cap F_j = \emptyset.$$
3. **(Inner Hub Branch $A_*$ — Full-Support Promotion and Coherent Phase Merging):** On $A_*$, every piece $l \in F_{\mathrm{full}}(A_*)$ satisfies $A_l \cap A_* = A_*$ and becomes a **$100\%$ full-support stabilizer state on $A_*$**, so the proper-subflat pieces on $A_*$ are restricted to $\mathcal{P}_{\mathrm{prop}}(A_*) := \{l \in [M] \setminus F_{\mathrm{full}}(A_*) : \emptyset \ne A_l \cap A_* \subsetneq A_*\}$. Moreover, any equivalence class $I_\alpha \subseteq F_{\mathrm{full}}(A_*)$ of pieces with constant relative phases $\overline{\tau_u}\tau_v|_{A_*} \equiv \zeta_{uv} \in \mu_4$ merges identically on $A_*$ into a single full-support piece $(\sum_{v \in I_\alpha} c_v \zeta_{u_\alpha v})\tau_{u_\alpha}|_{A_*}$, and any active deep 2-cell pair $\{l_1, l_2\} \subseteq F_{\mathrm{full}}(A_*)$ of depth $\ge e_{\mathrm{sh}}+3$ with $\overline{\tau_{l_1}}\tau_{l_2}|_{A_*} \equiv \zeta_{12}$ merges into a single shallow piece $(c_{l_1} + c_{l_2}\zeta_{12})\tau_{l_1}|_{A_*} \in \varpi^{-e_{\mathrm{sh}}} R$.

## Description

Establishes the dual action of the telescoping coset partition $F = A_* \sqcup \bigsqcup_{j=1}^m F_j$ when $A_* = \bigcap_{l \in T}(A_l \cap F)$ is an intersection hub: on every outer coset $F_j$, $A_* \cap F_j = \emptyset$ kills the $|T|$-way intersection $\bigcap_{l \in T}(A_l \cap F_j) = \emptyset$, while on the inner flat $A_*$, all pieces in $F_{\mathrm{full}}(A_*) \supseteq T$ cease to be proper subflats and collapse into the full-support single-flat sector on $A_*$.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 2 (Theorem 2.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N14.md`, under this card.

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 attacks/round35-repair/W2-A-report.md: the zero-loss clause is the multiplication by $\mathbf 1_{A_*}$ in its own proof of (1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N14.md`): Wrong. Tail of clause 3: with $\zeta_{12}$ the constant on $A_*$ and $A_*$ off the active cell, $c_{l_1}+c_{l_2}\zeta_{12}\notin\varpi^{-e_{\mathrm{sh}}}R$ (explicit $n=4$, $k=2$). True only for the S2242 atom phase. |
- 2026-10-30 Tail of clause 3 false: $n=4$, $k=2$, $A_*$ off the active cell (attacks/round36-referee/referee-N14.md); the rest stands as S4160, attacks/round36-referee/Z9-report.md.
