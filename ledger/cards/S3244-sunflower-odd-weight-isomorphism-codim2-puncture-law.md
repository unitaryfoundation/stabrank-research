---
id: S3244
aliases: [S3244]
kind: lemma
title: "Sunflower odd-weight isomorphism to Lambda_1(F_2^p) and codimension-2 hull puncture law"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2140, S2840, S2841, S4156]
assumes: []
concludes: []
related: [S0351, S0622, S2149, S3245, S2801]
proofs: [attacks/round31-argon/48-computational-wave3-chained-pipeline.md]
referees: [attacks/round35-repair/referee-R20.md]
tags: [sunflower, odd-weight-isomorphism, hull-puncture, codimension-2, round31, wave3]
statement_sha: 4c40a6f2762f760c
---

## Statement

In the setting of [[S2801]] and [[S2841]], let $\Omega_T^\circ := (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k$ be the layer-core of an active cell $C_T^H \setminus U_{\le T_*}$ ($n > k \ge 2$), and let $F_*(T) := \operatorname{aff}(\Omega_T^\circ) \subseteq A_T$ be its layer-core hull. Suppose $\{x_1, \dots, x_p\} \subseteq \Omega_T^\circ$ ($p \ge 3$) is a $p$-sunflower of core $K_0 \subseteq [n]$ ($r := |K_0| \in \{0, \dots, k-1\}$), so $\operatorname{supp}(x_i) \cap \operatorname{supp}(x_j) = K_0$ for all $1 \le i < j \le p$ and the petals $P_j := \operatorname{supp}(x_j) \setminus K_0$ are pairwise disjoint of size $|P_j| = k - r \ge 1$. Let $F_p := \operatorname{aff}(x_1, \dots, x_p) \subseteq F_*(T) \subseteq A_T$. Then:

1. **(Exact Odd-Weight Affine Isomorphism and $\Lambda_1(\mathbb{F}_2^p)$ Pullback):**
   Let $\operatorname{Odd}(\mathbb{F}_2^p) := \{\alpha \in \mathbb{F}_2^p : \sum_{j=1}^p \alpha_j \equiv 1 \pmod 2\} \cong \mathbb{F}_2^{p-1}$ be the odd-weight affine hyperplane of $\mathbb{F}_2^p$. The affine map
   $$\iota : \operatorname{Odd}(\mathbb{F}_2^p) \longrightarrow F_p = \operatorname{aff}(x_1, \dots, x_p), \qquad \iota(\alpha) := \sum_{j=1}^p \alpha_j x_j,$$
   is an affine bijection ($\dim F_p = p - 1$, $|F_p| = 2^{p-1}$) satisfying
   $$\operatorname{supp}\bigl(\iota(\alpha)\bigr) = K_0 \sqcup \bigsqcup_{j : \alpha_j = 1} P_j, \qquad \bigl|\iota(\alpha)\bigr| = r + |\alpha|(k - r) \qquad \forall \alpha \in \operatorname{Odd}(\mathbb{F}_2^p).$$
   Consequently, for each odd weight $2j + 1 \in \{1, 3, \dots, 2\lfloor(p-1)/2\rfloor + 1\}$, $\iota$ maps $\Lambda_{2j+1}(\mathbb{F}_2^p)$ bijectively onto $F_p \cap \Lambda_{k + 2j(k-r)}$, and at $j = 0$:
   $$F_p \cap \Lambda_k = \{x_1, \dots, x_p\}, \qquad \iota^{-1}\bigl(F_p \cap \Lambda_k\bigr) = \Lambda_1(\mathbb{F}_2^p) = \{e_1, \dots, e_p\}.$$

2. **(Codimension-$\ge 2$ Hull Puncture Law on $F_*(T)$ and $F_p$):**
   For every external flat $A_{l'}$ ($l' \in (H \setminus T) \cup L$), since $A_{l'} \cap \Omega_T^\circ = \emptyset$, if $F_*(T) \cap A_{l'} \ne \emptyset$ then
   $$\operatorname{codim}_{F_*(T)}\bigl(F_*(T) \cap A_{l'}\bigr) \ge 2,$$
   and if $F_p \cap A_{l'} \ne \emptyset$ then
   $$\operatorname{codim}_{F_p}\bigl(F_p \cap A_{l'}\bigr) \ge 2 \qquad \Bigl(\text{equivalently, } \operatorname{codim}_{\operatorname{Odd}(\mathbb{F}_2^p)}\bigl(\iota^{-1}(F_p \cap A_{l'})\bigr) \ge 2\Bigr).$$

## Description

Establishes the exact affine isomorphism $\iota : \operatorname{Odd}(\mathbb{F}_2^p) \xrightarrow{\sim} F_p = \operatorname{aff}(x_1, \dots, x_p)$ for any $p$-sunflower $\{x_1, \dots, x_p\} \subseteq \Omega_T^\circ \cap \Lambda_k$, showing that $\iota^{-1}(F_p \cap \Lambda_k) = \Lambda_1(\mathbb{F}_2^p) = \{e_1, \dots, e_p\}$ while every external flat $A_{l'}$ ($l' \notin T$) meeting $F_*(T)$ or $F_p$ has relative codimension at least $2$.

## Evidence

Proved in `attacks/round31-argon/48-computational-wave3-chained-pipeline.md`, Section 3.1 (Lemma 3.1), and verified numerically in [[S3245]].

## History

- 2026-10-22 created in round 31 wave 3 by agent 48.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R20.md`): Correct. $\iota$ bijection, weight law and both codimension claims checked line by line; self-contained. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2802 entry unclear in the text.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801 edge dropped; it gives setting only, the Statement defines $\Omega_T^\circ$ itself, and clause 2 is self-contained (R20).
- 2026-10-30 attacks/round36-referee/Z2-report.md: self-contained (attacks/round37-referee/referee-R20.md); route 48 cites neither S2420 nor S2421; edges dropped.
- 2026-10-30 Round 36: route 48 never cites S2800 and R20 found the lemma self-contained; edge dropped; attacks/round36-referee/Z5-report.md.
- 2026-10-30 Conclusions of S2842 unchanged in S4156; attacks/round36-referee/Z8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
