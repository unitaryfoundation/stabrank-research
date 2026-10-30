---
id: S3120
aliases: [S3120]
kind: theorem
title: "Sunflower-to-Lambda1(F2^p) affine isomorphism theorem and odd-hyperplane W-state pullback on Dicke cells"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 42
uses: [S0001, S0030, S2140, S2541, S2820, S2822, S2840, S2841, S2842]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-11]
referees: []
tags: [dicke, sunflower-subflat, W-state-pullback, affine-isomorphism, outside-layer-subflat, round31]
superseded_by: S3950
statement_sha: f9035689595282ec
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$ ($k \ge 1$), fix $T_* \ge k$, and let $\Omega_T^\circ := C_T^H \setminus U_{\le T_*}$ (or $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$) be any realized punctured cell of a high subset $T \subseteq H$. Suppose $E_T := \Omega_T^\circ \cap \Lambda_k$ contains a $p$-sunflower $\{x_1, \dots, x_p\} \subseteq E_T$ ($p \ge 3$) with core $S = \bigcap_{i=1}^p \mathrm{supp}(x_i)$ ($|S| = r \in \{0, 1, \dots, k-1\}$) and pairwise disjoint petals $P_i := \mathrm{supp}(x_i) \setminus S$ ($|P_i| = k - r \ge 1$). Set $v_0 := \mathbf{1}_S \in \mathbb{F}_2^n$ and $v_i := \mathbf{1}_{P_i} \in \mathbb{F}_2^n$ ($1 \le i \le p$), so $x_i = v_0 + v_i$, and define $\iota : \mathrm{Odd}(\mathbb{F}_2^p) \to F_p := \mathrm{aff}_{\mathbb{F}_2}(x_1, \dots, x_p) \subseteq F_*(T) \subseteq A_T^{(k)}$ and its full-cube extension $\tilde{\iota} : \mathbb{F}_2^p \to \widetilde{F}_p := v_0 + \mathrm{span}_{\mathbb{F}_2}(v_1, \dots, v_p)$ by
$$\iota(c) := v_0 + \sum_{i=1}^p c_i v_i = \sum_{i=1}^p c_i x_i \quad \big(c \in \mathrm{Odd}(\mathbb{F}_2^p)\big), \qquad \tilde{\iota}(c) := v_0 + \sum_{i=1}^p c_i v_i \quad \big(c \in \mathbb{F}_2^p\big).$$
1. **(Exact Weight-Affine Isomorphism onto $\Lambda_1(\mathbb{F}_2^p)$):** The map $\tilde{\iota} : \mathbb{F}_2^p \xrightarrow{\sim} \widetilde{F}_p$ is an injective $\mathbb{F}_2$-affine isomorphism restricting to $\iota : \mathrm{Odd}(\mathbb{F}_2^p) \xrightarrow{\sim} F_p$ of dimension $p - 1$, and for every $c \in \mathbb{F}_2^p$, $|\tilde{\iota}(c)| = r + |c|(k - r)$. Consequently, $|\tilde{\iota}(c)| = k \iff |c| = 1 \iff c \in \Lambda_1(\mathbb{F}_2^p) = \{e_1, \dots, e_p\}$, so
   $$\iota^{-1}\big(F_p \cap \Lambda_k(\mathbb{F}_2^n)\big) = \tilde{\iota}^{-1}\big(\widetilde{F}_p \cap \Lambda_k(\mathbb{F}_2^n)\big) = \Lambda_1(\mathbb{F}_2^p) = \{e_1, \dots, e_p\}, \qquad \mathbf{1}_{\Lambda_k} \circ \iota = \mathbf{1}_{\Lambda_1(\mathbb{F}_2^p)}\big|_{\mathrm{Odd}(\mathbb{F}_2^p)}.$$
2. **(Exact Pullback of Swap Pairs and Codimension-2 Outside-Layer Subflats $F_p^{\{i_1, i_2\}}$):** For every $1 \le i < j \le p$, $\mathrm{d}\iota(e_i + e_j) = x_i + x_j = \mathbf{1}_{P_i} + \mathbf{1}_{P_j} \in \mathrm{dir}(F_p)$, and the $(p-3)$-dimensional outside-layer subflat of `S2822(2)` is $F_p^{\{i_1, i_2\}} = \iota(\{c \in \mathrm{Odd}(\mathbb{F}_2^p) : c_{i_1} = c_{i_2} = 1\}) \subseteq \Lambda_{3k - 2r} \cup \Lambda_{5k - 4r} \cup \dots \subseteq F_p \setminus \Lambda_k$.
3. **(Exact Stabilizer Decomposition Pullback to $\mathrm{Odd}(\mathbb{F}_2^p)$):** Pulling back $\mathbf{1}_{\Lambda_k}$ along $\iota$ yields
   $$\mathbf{1}_{\Lambda_1(\mathbb{F}_2^p)}(c) = \sum_{l \in T} c_l (\tau_l \circ \iota)(c) + \sum_{l' \in (L \cup H) \setminus T} c_{l'} (\tau_{l'} \circ \iota)(c)\, \mathbf{1}_{W_{l'}}(c) \qquad \forall c \in \mathrm{Odd}(\mathbb{F}_2^p),$$
   where every piece $l \in T$ has full support $\mathrm{Odd}(\mathbb{F}_2^p)$ and every external subflat $W_{l'} := \iota^{-1}(F_p \cap A_{l'})$ ($l' \notin T$) satisfies $W_{l'} \cap \Lambda_1(\mathbb{F}_2^p) = \emptyset$.

## Description

Establishes that any $p$-sunflower $\{x_1, \dots, x_p\} \subseteq \Omega_T^\circ \cap \Lambda_k$ of core size $r < k$ induces a canonical affine isomorphism $\iota : \mathrm{Odd}(\mathbb{F}_2^p) \xrightarrow{\sim} F_p = \mathrm{aff}_{\mathbb{F}_2}(x_1, \dots, x_p)$ (extending to $\tilde{\iota} : \mathbb{F}_2^p \xrightarrow{\sim} \widetilde{F}_p$) under which $F_p \cap \Lambda_k(\mathbb{F}_2^n)$ is literally the $k = 1$ W-state layer $\Lambda_1(\mathbb{F}_2^p) = \{e_1, \dots, e_p\}$, all pieces $l \in T$ have full support on $\mathrm{Odd}(\mathbb{F}_2^p)$, and all external flats $l' \notin T$ are disjoint from $\Lambda_1(\mathbb{F}_2^p)$.

## Evidence

Proved in `attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md` Section 1 (Theorem 1.1) and verified in `scripts/r31_42_sunflower_collapse_check.py`.

## History

- 2026-10-22: Created in Round 31 Wave 3 (branch `argon`) by Agent 42.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Overclaimed. (1), (2) correct. On the deep branch a shallow piece can contain $x_i$ (Ex A), so $W_{l'}\cap\Lambda_1\ne\emptyset$. $F_*(T)\subseteq A_T^{(k)}$ is false. $C_T^H$ branch otherwise Correct. |
- 2026-10-30 attacks/round35-repair/W2-I-report.md: (3) is false on the deep branch; (1), (2) are already in S3360, S2841, S2822, and S3950 holds the cell content.
