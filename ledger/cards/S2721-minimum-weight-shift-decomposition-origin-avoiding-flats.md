---
id: S2721
aliases: [S2721]
kind: theorem
status: refereed
priority: high
tags: [Dicke, affine-flats, origin-avoiding, shifted-subflat, matching-bound, column-multiplicity]
uses: [S0047, S1640, S2140, S2560, S2561, S2604, S2720]
related: [S2562, S2568, S2722, S2723, S2724, S2725, S2727, S2728]
created: 2026-10-22
updated: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-22
title: "Minimum-weight shift decomposition of origin-avoiding flats, shifted free-odd subflat Q_1(A), and matching rank bound on weight-2 coset words"
proofs: [attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md]
referees: [attacks/round35-repair/referee-R06.md]
statement_sha: 77c68c1578455f9b
---

## Statement

Let $A = \{x \in \mathbb{F}_2^n : M x = b\} \subseteq \mathbb{F}_2^n$ be a $d$-dimensional origin-avoiding affine flat ($0 \notin A$, $b \ne 0$). Let $w_{\min}(A) := \min_{x \in A} |x_{[n] \setminus C_0(A)}| = \min_{u \in \bar{A}} |u| \ge 1$ be the minimum non-free Hamming weight of $A$, and let $S_1(A) := \{i \in [n] : e_i \in A\} = A \cap \Lambda_1$ of size $s_1(A) := |S_1(A)|$. Then:
1. **(Classification by $w_{\min}(A)$ and Structure of $S_1(A)$):** We have $S_1(A) = C_b(A) \subseteq [n] \setminus C_0(A)$, so $S_1(A)$ is a single column equivalence class of $A$ disjoint from $C_0(A)$ with $s_1(A) = s_b(A) \le s_{\max}(A)$. Moreover, $w_{\min}(A) = 1 \iff s_1(A) \ge 1 \iff A \cap \Lambda_1 \ne \emptyset$, and $w_{\min}(A) \ge 2 \iff s_1(A) = 0 \iff A \cap (\Lambda_0 \cup \Lambda_1) = \emptyset$.
2. **(Canonical Shifted Free-Odd Subflat $Q_1(A)$ for $w_{\min}(A) = 1$):** Whenever $w_{\min}(A) = 1$ ($s_1(A) \ge 1$), the unique weight-1 word in $\bar{A}$ is $e_b$, and the fiber $\pi_A^{-1}(e_b) \subseteq A$ contains the $(s_0(A) + s_1(A) - 1)$-dimensional **shifted free-odd affine subflat**
   $$Q_1(A) := \mathbb{F}_2^{C_0(A)} \times \mathrm{Odd}(S_1(A)) \times \{0\}_{[n] \setminus (C_0(A) \sqcup S_1(A))} \subseteq \pi_A^{-1}(e_b) \subseteq A,$$
   which satisfies for every $0 \le w \le n$:
   $$\big|Q_1(A) \cap \Lambda_w\big| = \sum_{m=0}^{\lfloor (w-1)/2 \rfloor} \binom{s_1(A)}{2m+1} \binom{s_0(A)}{w - 2m - 1}.$$
   In particular, $|Q_1(A) \cap \Lambda_1| = s_1(A)$, $|Q_1(A) \cap \Lambda_2| = s_1(A) s_0(A)$, and for each $i_* \in S_1(A)$, $Q_1(A)$ contains the $s_0(A)$-dimensional shifted coordinate subcube $Q_{1, i_*}(A) := e_{i_*} + (\mathbb{F}_2^{C_0(A)} \times \{0\}) \subseteq A$ with $|Q_{1, i_*}(A) \cap \Lambda_k| = \binom{s_0(A)}{k-1}$ and $2^{s_0(A)} - \binom{s_0(A)}{k-1}$ outside-layer points. Every other codeword $u \in \bar{A} \setminus \{e_b\}$ either has $|u| = 2$ with $u_b = 0$ or has $|u| \ge 3$.
3. **(Matching Linear-Independence Bound on $N_2(\bar{A})$ and $N_2^{\mathrm{odd}}(A)$):** The weight-2 words in $\bar{A} \cap \Lambda_2(q_{\mathrm{nz}}(A)) = \{e_v + e_w : v, w \in \mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\},\, v + w = b\}$ form a matching of pairwise disjoint pairs $\{v, w\}$ in $\mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}$ whose cardinality $N_2(\bar{A}) = |\bar{A} \cap \Lambda_2(q_{\mathrm{nz}}(A))|$ satisfies
   $$N_2(\bar{A}) \le \begin{cases} \min\!\big(\lfloor (q_{\mathrm{nz}}(A) - 1)/2 \rfloor,\; d_{\mathrm{code}}(A)\big) & \text{if } w_{\min}(A) = 1\ (s_1(A) \ge 1), \\ \min\!\big(\lfloor q_{\mathrm{nz}}(A)/2 \rfloor,\; d_{\mathrm{code}}(A) + 1\big) & \text{if } w_{\min}(A) = 2\ (s_1(A) = 0), \\ 0 & \text{if } w_{\min}(A) \ge 3, \end{cases}$$
   and consequently
   $$|A_{\mathrm{rest}} \cap \Lambda_2| = N_2^{\mathrm{odd}}(A) \le \min\!\left(\frac{s_{\max}(A)}{2}\big(n - s_0(A) - s_1(A)\big),\; s_{\max}(A)^2\big(d_{\mathrm{code}}(A) + \mathbf{1}_{s_1(A)=0}\big),\; \left\lfloor \frac{(d - s_0(A) + 2)^2}{4} \right\rfloor\right).$$

## Description

Establishes the exact minimum-weight shift structure of origin-avoiding flats $A$ ($0 \notin A$). When $w_{\min}(A) = 1$, $A \cap \Lambda_1 = S_1(A) = C_b(A)$ is a single column class and $A$ contains the canonical $(s_0(A) + s_1(A) - 1)$-dimensional shifted free-odd subflat $Q_1(A) = \mathbb{F}_2^{C_0(A)} \times \mathrm{Odd}(S_1(A)) \times \{0\}$. Furthermore, because the solutions $\{v, w\}$ to $v + w = b$ are pairwise disjoint in $\mathcal{V}_{\mathrm{nz}}(A) \setminus \{b\}$, their associated codewords in $\bar{A}_0$ are linearly independent, bounding $N_2(\bar{A}) \le d_{\mathrm{code}}(A) + \mathbf{1}_{s_1(A)=0}$.

## Evidence

Proved in `attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md` (Section 2, Theorem 2.1) and verified across $929$ origin-avoiding flats in `scripts/r31_22_origin_dichotomy_check.py`.

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 22.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R06.md`): Correct. Classification, $Q_1(A)$ counts, matching independence and all three bounds on $N_2^{\mathrm{odd}}$ check; S2604(2) applied to $A_{\mathrm{rest}}$ rechecked independently. |
