---
id: S3140
aliases: [S3140]
kind: lemma
title: "Hull (k-1)-subset swap-class uniqueness law, variable-support Steiner degree-drop bound, and ambient free-cone structure"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2420, S2541, S2560, S2820, S2821]
related: [S0351, S0622, S2149, S2702, S3141, S3142, S3143]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
tags: [dicke, layer-hull, swap-classes, steiner-bound, degree-drop, free-cone]
superseded_by: S3959
statement_sha: 4144725a96eb16de
---

## Statement

Let $A \subseteq \mathbb{F}_2^n$ be an affine flat with $A \cap \Lambda_k \ne \emptyset$ ($k \ge 2$), let $A^{(k)} = \mathrm{aff}(A \cap \Lambda_k)$ have dimension $d = d^{(k)}(A)$, 1-fixed core size $r_1 = |F_1(A^{(k)})| < k$, reduced layer weight $k' := k - r_1 \ge 1$, variable support $V_{\mathrm{var}}(A^{(k)}) = \bigsqcup_{w \in \mathcal{V}_{\mathrm{nz}}(A^{(k)})} C_w(A^{(k)})$ of size $|V_{\mathrm{var}}(A^{(k)})| \le \min(n - r_1,\; (k - r_1)(d + 1))$, hull swap class sizes $s_w^{(k)}(A) := |C_w(A^{(k)})| \ge 1$, and maximum hull swap multiplicity $s_{\max}^{(k)}(A) := \max_w s_w^{(k)}(A)$. Set $\widetilde{A} := A^{(k)}|_{V_{\mathrm{var}}(A^{(k)})}$ so that $A \cap \Lambda_k \cong \widetilde{A} \cap \Lambda_{k'}$.

1. **(Hull $(k'-1)$-Subset Swap-Class Uniqueness Law):** For every $(k' - 1)$-subset $S \in \binom{V_{\mathrm{var}}(A^{(k)})}{k' - 1}$, define the completion fiber
   $$\mathrm{Ext}_{\widetilde{A}}(S) := \big\{i \in V_{\mathrm{var}}(A^{(k)}) \setminus S : \mathbf{1}_{S \sqcup \{i\}} \in \widetilde{A} \cap \Lambda_{k'}\big\}.$$
   Whenever $\mathrm{Ext}_{\widetilde{A}}(S) \ne \emptyset$, there exists a unique hull swap class $C_{w(S)}(A^{(k)})$ ($w(S) \in \mathcal{V}_{\mathrm{nz}}(A^{(k)})$) such that
   $$\mathrm{Ext}_{\widetilde{A}}(S) = C_{w(S)}(A^{(k)}) \setminus S, \qquad \big|\mathrm{Ext}_{\widetilde{A}}(S)\big| = s_{w(S)}^{(k)}(A) - \big|C_{w(S)}(A^{(k)}) \cap S\big| \le s_{\max}^{(k)}(A).$$

2. **(Universal Variable-Support Steiner Degree-Drop Bound):** Double-counting the incidence set $\{(S, z) \in \binom{V_{\mathrm{var}}(A^{(k)})}{k' - 1} \times (\widetilde{A} \cap \Lambda_{k'}) : S \subseteq \mathrm{supp}(z)\}$ gives
   $$(k - r_1)\, |A \cap \Lambda_k| = \sum_{S \in \binom{V_{\mathrm{var}}(A^{(k)})}{k - r_1 - 1}} \big|\mathrm{Ext}_{\widetilde{A}}(S)\big| \le s_{\max}^{(k)}(A) \binom{|V_{\mathrm{var}}(A^{(k)})|}{k - r_1 - 1},$$
   and hence
   $$|A \cap \Lambda_k| \le \frac{s_{\max}^{(k)}(A)}{k - r_1} \binom{|V_{\mathrm{var}}(A^{(k)})|}{k - r_1 - 1} \le \frac{s_{\max}^{(k)}(A)}{k - r_1} \binom{\min\!\big(n - r_1,\; (k - r_1)(d^{(k)}(A) + 1)\big)}{k - r_1 - 1} \le \frac{s_{\max}^{(k)}(A)}{k}\binom{n}{k - 1}.$$

3. **(Exact Structure of the Ambient Free Cone $C_0(A)$ on $A^{(k)}$):** For the ambient flat $A = \mathbb{F}_2^{C_0(A)} \times A_{\mathrm{red}}$ (`S2560`), every hull swap class $C_w(A^{(k)})$ is either contained in $C_0(A)$ or disjoint from $C_0(A)$. Moreover, if $C_0(A) \not\subseteq F_0(A^{(k)}) \cup F_1(A^{(k)})$, then $C_0(A) \subseteq V_{\mathrm{var}}(A^{(k)})$ and:
   - if there exists $j \in \{0, 1, \dots, k - 1\}$ with $A_{\mathrm{red}} \cap \Lambda_j \ne \emptyset$ and $1 \le k - j \le s_0(A) - 1$ (which holds in particular whenever $s_0(A) \ge k + 1$), then $C_0(A)$ is a single hull swap class of $A^{(k)}$ of size $s_0(A) \le s_{\max}^{(k)}(A)$;
   - otherwise, $s_0(A) \le k$ is an even positive integer and $C_0(A)$ splits into $s_0(A)$ singleton hull swap classes of size $1$.

## Description

Proves that any two weight-$k'$ vectors in the reduced $k$-layer hull $\widetilde{A} = A^{(k)}|_{V_{\mathrm{var}}(A^{(k)})}$ sharing $k' - 1$ coordinates differ by a weight-2 vector $e_i + e_j \in \mathrm{dir}(\widetilde{A})$, forcing all completions of any $(k'-1)$-subset $S$ to form the complement $C_{w(S)}(A^{(k)}) \setminus S$ of $S$ in a single hull swap class. Double-counting $(S, z)$ drops the degree of $|A \cap \Lambda_k|$ in $|V_{\mathrm{var}}(A^{(k)})|$ (and in $n$) from $k$ to $k - 1$ multiplied by $s_{\max}^{(k)}(A)/k$.

## Evidence

Proved in `attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md` (§1, Lemma 1.1) and verified computationally in `scripts/r31_43_distance4_hull_quotient_check.py`.

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R17.md`, under this card.

## History

- 2026-10-22 created in Round 31 Wave 3 by Agent 43.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R17.md`): Wrong. (1), (2) proved. (3) second bullet false: $k=2$, $A=\mathbb{F}_2\times\{110,001\}$ has $s_0=1$; $k=3$, $A=\mathbb{F}_2^3\times\{000,111\}$ has $s_0=3$. "Even" does not follow. |
- 2026-10-30 attacks/round35-repair/W2-I-report.md: only "even" in (3) is false; (1), (2) and corrected (3) are S3958, S3959, S3960.
