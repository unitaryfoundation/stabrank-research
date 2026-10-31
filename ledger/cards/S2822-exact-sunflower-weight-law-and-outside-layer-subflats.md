---
id: S2822
aliases: [S2822]
kind: theorem
title: "Exact Hamming weight law on anchored sunflowers in Dicke layer hulls and 100-percent outside-layer sunflower subflats"
status: refereed
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N11.md]
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S4101]
related: [S0338, S0351, S2823, S2824]
proofs: [attacks/round31-argon/27-layer-hull-compression-k2-k3.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, layer-hull, sunflower, outside-layer-protrusion, affine-subflat]
statement_sha: 7ab4997614c9e904
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 1$). Suppose $x_0, x_1, \dots, x_m \in A \cap \Lambda_k$ ($m \ge 2$) form an $(m+1)$-sunflower with core $K \subsetneq \mathrm{supp}(x_0)$ of size $k - t_*$ ($1 \le t_* \le k$) and pairwise disjoint petals $P_r := \mathrm{supp}(x_r) \setminus K$ ($0 \le r \le m$) of size $t_*$. Equivalently, let $v_j := x_j + x_0 \in \mathrm{dir}(A^{(k)})$ ($1 \le j \le m$) share the common inner support $I(v_j) := \mathrm{supp}(v_j) \cap \mathrm{supp}(x_0) = P_0$ of size $t_*$ and have pairwise disjoint outer petals $O(v_j) := \mathrm{supp}(v_j) \setminus \mathrm{supp}(x_0) = P_j$ of size $t_*$. Then:

1. **(Linear Independence and Exact Sunflower Weight Law):** The vectors $v_1, \dots, v_m \in \mathrm{dir}(A^{(k)})$ are linearly independent over $\mathbb{F}_2$, spanning the $m$-dimensional affine subflat $F_{\mathrm{sun}} := x_0 + \mathrm{span}_{\mathbb{F}_2}(v_1, \dots, v_m) \subseteq A^{(k)} \subseteq A$, and for every subset $J \subseteq [m]$, the point $y_J := x_0 + \sum_{j \in J} v_j \in F_{\mathrm{sun}}$ has exact Hamming weight
   $$|y_J| = \left|x_0 + \sum_{j \in J} v_j\right| = k + 2\left\lfloor \frac{|J|}{2} \right\rfloor t_*.$$

2. **(Exact Layer Stratification of $F_{\mathrm{sun}}$ and 100%-Outside-Layer Codimension-2 Subflat):**
   - Inside $F_{\mathrm{sun}}$, only the $m + 1$ sunflower vertices ($|J| \le 1$) lie in $\Lambda_k$; for each $1 \le p \le \lfloor m/2 \rfloor$, $\binom{m+1}{2p+1}$ points of $F_{\mathrm{sun}}$ lie in $\Lambda_{k + 2p t_*}$, for a total of $2^m - m - 1$ points in $F_{\mathrm{sun}} \setminus \Lambda_k$.
   - The $(m - 1)$-dimensional even-combination subflat $F_{\mathrm{sun}}^{\mathrm{even}} := \{y_J : J \subseteq [m],\ |J| \text{ even}\} \subseteq F_{\mathrm{sun}}$ intersects $\Lambda_k$ in the unique point $\{x_0\}$, with $2^{m-1} - 1$ points in $A^{(k)} \setminus \Lambda_k$.
   - The $(m - 2)$-dimensional affine subflat
     $$F_{\mathrm{sun}}^{\{1,2\}} := (x_0 + v_1 + v_2) + \mathrm{span}_{\mathbb{F}_2}(v_3, \dots, v_m) = \big\{y_J : \{1, 2\} \subseteq J \subseteq [m]\big\} \subseteq F_{\mathrm{sun}} \subseteq A^{(k)}$$
     satisfies $F_{\mathrm{sun}}^{\{1,2\}} \cap \Lambda_{\le k} = \emptyset$ and lies $100\%$ inside $\bigcup_{p=1}^{\lfloor m/2 \rfloor} \Lambda_{k + 2p t_*} \subseteq A^{(k)} \setminus \Lambda_k$.

## Description

Proves the exact Hamming weight formula $|x_0 + \sum_{j \in J} v_j| = k + 2\lfloor |J|/2 \rfloor t_*$ on the affine span of any $(m+1)$-sunflower in $A \cap \Lambda_k$, showing that fixing $1, 2 \in J$ carves out an $(m-2)$-dimensional affine subflat $F_{\mathrm{sun}}^{\{1,2\}} \subseteq A^{(k)}$ that lies $100\%$ in $\Lambda_{\ge k + 2t_*} \subseteq A^{(k)} \setminus \Lambda_k$.

## Evidence

Proved in `attacks/round31-argon/27-layer-hull-compression-k2-k3.md` (§3, Theorem 3.1) and verified in `scripts/r31_27_layer_hull_check.py`.

## History

- 2026-10-22 created in Round 31 Wave 2 by Agent 27.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N11.md`): Minor. Independence, weight law and all counts check by hand. Only slip: the chain $\bigcup_p\Lambda_{k+2pt_*}\subseteq A^{(k)}\setminus\Lambda_k$ is literally false and means points of $F$. |
- 2026-10-30 Only the definition of $A^{(k)}$ is used (N11), now S4101. See attacks/round36-referee/Z3-report.md.
- 2026-10-30 attacks/round36-referee/Z7-report.md: listed, never invoked; only the definition of $A^{(k)}$ is used (attacks/round36-referee/referee-N11.md).
