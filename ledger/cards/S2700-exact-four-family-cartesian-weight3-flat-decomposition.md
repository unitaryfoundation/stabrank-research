---
id: S2700
aliases: [S2700]
kind: theorem
status: refereed
priority: high
title: "Exact four-family Cartesian weight-3 decomposition of affine flats meeting the third Dicke layer"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S0001, S1640, S2560, S2561]
related: [S0351, S2562, S2701, S2702, S2704, S2705]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
tags: [Dicke, third-layer, affine-flats, column-classes, free-subcube, exact-decomposition]
referees: [attacks/round35-repair/referee-R05.md]
statement_sha: 28f2a55d20f6490d
---

## Statement

Let $n \ge 3$ and let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a non-empty $d$-dimensional affine flat with free coordinate cone $C_0(A) = \{i \in [n] : M e_i = 0\}$ of size $s_0(A) = |C_0(A)|$, non-zero column equivalence classes $C_v(A) = \{i \in [n] : M e_i = v\}$ ($v \in \mathcal{V}_{\mathrm{nz}}(A) \subseteq \mathbb{F}_2^{n-d} \setminus \{0\}$) of sizes $s_v(A) = |C_v(A)| \ge 1$, and Cartesian factorization $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ (`S2560`). Define $P(A) := \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{s_v(A)}{2}$, $P_b(A) := \frac{1}{2}\sum_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} s_v(A) s_{v+b}(A)$ (for $b \ne 0$), and
$$N_3^{\mathrm{odd}}(A) := \sum_{\substack{\{v_1, v_2, v_3\} \in \binom{\mathcal{V}_{\mathrm{nz}}(A)}{3} \\ v_1 + v_2 + v_3 = b}} s_{v_1}(A) s_{v_2}(A) s_{v_3}(A).$$
Then $A \cap \Lambda_3$ partitions into four disjoint Cartesian slices $\mathcal{F}_{3,j}(A) := \Lambda_{3-j}(C_0(A)) \times (A_{\mathrm{red}} \cap \Lambda_j([n]\setminus C_0(A)))$ ($j \in \{0, 1, 2, 3\}$) with the following exact structure:

1. **(Origin-Containing Regime $0 \in A \iff b = 0$):**
   - $\mathcal{F}_{3,0}(A) = \binom{C_0(A)}{3} \times \{0\}$, with $|\mathcal{F}_{3,0}(A)| = \binom{s_0(A)}{3}$;
   - $\mathcal{F}_{3,1}(A) = \emptyset$, with $|\mathcal{F}_{3,1}(A)| = 0$;
   - $\mathcal{F}_{3,2}(A) = C_0(A) \times \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{C_v(A)}{2}$, with $|\mathcal{F}_{3,2}(A)| = s_0(A) P(A)$;
   - $\mathcal{F}_{3,3}(A) = \{0\} \times (A_{\mathrm{red}} \cap \Lambda_3)$ consists purely of triples with coordinates in three distinct non-zero column classes summing to $0$, with $|\mathcal{F}_{3,3}(A)| = N_3^{\mathrm{odd}}(A)$;
   - consequently, $|A \cap \Lambda_3| = \binom{s_0(A)}{3} + s_0(A) P(A) + N_3^{\mathrm{odd}}(A)$.

2. **(Origin-Avoiding Regime $0 \notin A \iff b \ne 0$):**
   - $\mathcal{F}_{3,0}(A) = \emptyset$, with $|\mathcal{F}_{3,0}(A)| = 0$;
   - $\mathcal{F}_{3,1}(A) = \binom{C_0(A)}{2} \times C_b(A)$, where $A_{\mathrm{red}} \cap \Lambda_1 = C_b(A)$ is at most a single column class, with $|\mathcal{F}_{3,1}(A)| = \binom{s_0(A)}{2} s_b(A)$;
   - $\mathcal{F}_{3,2}(A) = C_0(A) \times \bigsqcup_{\{v, v+b\} \subseteq \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} (C_v(A) \times C_{v+b}(A))$, with $|\mathcal{F}_{3,2}(A)| = s_0(A) P_b(A)$;
   - $\mathcal{F}_{3,3}(A) = \mathcal{F}_{3,3}^{\mathrm{pair}}(A) \sqcup \mathcal{F}_{3,3}^{\mathrm{odd}}(A)$, where $|\mathcal{F}_{3,3}^{\mathrm{pair}}(A)| = \binom{s_b(A)}{3} + s_b(A)\sum_{v \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}} \binom{s_v(A)}{2}$ and $|\mathcal{F}_{3,3}^{\mathrm{odd}}(A)| = N_3^{\mathrm{odd}}(A)$;
   - consequently, $|A \cap \Lambda_3| = \binom{s_0(A)}{2} s_b(A) + s_0(A) P_b(A) + \binom{s_b(A)}{3} + s_b(A)\sum_{v \notin \{0, b\}} \binom{s_v(A)}{2} + N_3^{\mathrm{odd}}(A)$.

## Description

Proved in Theorem 1.1 of `attacks/round31-argon/21-column-class-meet-3way-k3.md`. By [[S2560]], $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ where $A_{\mathrm{red}}$ has no free coordinates ($h_i = M e_i \ne 0$ for all $i \notin C_0(A)$). Evaluating $A_{\mathrm{red}} \cap \Lambda_j$ for $j = 0, 1, 2, 3$ in both $b = 0$ and $b \ne 0$ gives the exact four-family classification and shows that the $\binom{s_0(A)}{2}$ term vanishes identically whenever $0 \in A$, while the $\binom{s_0(A)}{3}$ term vanishes identically whenever $0 \notin A$.

## Evidence

- Proof: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§1, Theorem 1.1).
- Computational verification: `scripts/r31_21_verify.py` (`S2709`).

## History

- 2026-10-22: Created and proved by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Correct. The case analysis of $A_{\mathrm{red}} \cap \Lambda_j$, $j \le 3$, is complete in both regimes; every set, size and sum checks, including three equal classes and $b \notin \mathcal{V}_{\mathrm{nz}}$. 
