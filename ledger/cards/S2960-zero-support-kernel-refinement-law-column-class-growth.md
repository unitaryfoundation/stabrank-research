---
id: S2960
aliases: [S2960]
kind: theorem
title: "Zero-support kernel refinement law, non-refining flat disjointness, and monotone column-class growth"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S1640, S2140, S2560, S2760, S2761]
assumes: []
concludes: []
related: [S2149, S2762, S2763, S2961, S2962, S2963, S2964, S2965]
proofs: [attacks/round31-argon/34-singleton-pinning-downward-cascade.md]
referees: [attacks/round35-repair/referee-R10.md]
tags: [Dicke, affine-flats, zero-support-kernel, column-classes, refinement-law, codimension]
statement_sha: 7ab060fe7c004629
---

## Statement

Let $A_T = \bigcap_{l \in T} A_l \subseteq \mathbb{F}_2^n$ be a non-empty intersection flat with free coordinate class $C_0(A_T)$ ($s_0(A_T) = |C_0(A_T)|$), non-zero column equivalence classes $\{C_v(A_T)\}_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)}$ ($s_v(A_T) = |C_v(A_T)|$), and ambient kernel dimension $d_{\ker}(A_T) := s_0(A_T) + d_{\mathrm{pair}}(A_T) = n - |\mathcal{V}_{\mathrm{nz}}(A_T)|$. For any $x_0 \in A_T \cap \Lambda_k$, let $C_0^{(0)}(x_0) := C_0(A_T) \setminus \mathrm{supp}(x_0)$, $C_v^{(0)}(x_0) := C_v(A_T) \setminus \mathrm{supp}(x_0)$, and let
$$E_0 := E_{\ker}^{(0)}(x_0) = x_0 + V_{\ker}^{(0)}(x_0; A_T), \qquad V_{\ker}^{(0)}(x_0; A_T) = \mathbb{F}_2^{C_0^{(0)}(x_0)} \oplus \bigoplus_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} \mathrm{Even}\!\big(C_v^{(0)}(x_0)\big) \subseteq \mathrm{dir}(A_T)$$
be the upward zero-support kernel subflat of dimension $d_0 := d_{\ker}^{(0)}(x_0; A_T) \ge d_{\ker}(A_T) - k$ (`S2761`). Let $A' = \{x \in \mathbb{F}_2^n : M' x = b'\}$ ($M' \in \mathbb{F}_2^{c' \times n}$) be any affine flat (or deeper intersection flat $A_{T'}$). Let $M'$ partition $C_0^{(0)}(x_0) = C_{0,0}^{(0)} \sqcup C_{0,1}^{(0)} \sqcup \dots \sqcup C_{0, r_0^{(0)}}^{(0)}$ into its zero-column subset $C_{0,0}^{(0)} = C_0(A_T \cap A') \setminus \mathrm{supp}(x_0)$ and $r_0^{(0)} \ge 0$ non-empty column classes with distinct non-zero column vectors $u_1, \dots, u_{r_0^{(0)}} \in \mathbb{F}_2^{c'} \setminus \{0\}$, and partition each non-empty $C_v^{(0)}(x_0)$ ($v \in \mathcal{V}_{\mathrm{nz}}(A_T)$) into $r_v^{(0)} \ge 1$ non-empty column classes with distinct column vectors $w_{v,1}, \dots, w_{v, r_v^{(0)}} \in \mathbb{F}_2^{c'}$. Then:

1. **(Exact Block-Parity Rank Formula for Relative Codimension on $E_{\ker}^{(0)}(x_0)$):** Whenever $E_0 \cap A' \ne \emptyset$ (pick $y_0 \in E_0 \cap A'$), $E_0 \cap A' = y_0 + (V_{\ker}^{(0)}(x_0; A_T) \cap \mathrm{dir}(A')) \supseteq y_0 + V_{\ker}^{(0)}(x_0; A_T \cap A')$, and its relative codimension $c_{E_0}(A') := \mathrm{codim}_{E_0}(E_0 \cap A')$ equals
   $$c_{E_0}(A') = \mathrm{rank}_{\mathbb{F}_2}\!\left(\big\{u_a : 1 \le a \le r_0^{(0)}\big\} \cup \bigcup_{v \in \mathcal{V}_{\mathrm{nz}}(A_T) : |C_v^{(0)}(x_0)| \ge 2} \big\{w_{v, a} + w_{v, r_v^{(0)}} : 1 \le a \le r_v^{(0)} - 1\big\}\right),$$
   with quotient dimension $\dim(E_0 \cap A') - d_{\ker}^{(0)}(x_0; A_T \cap A') = \big(r_0^{(0)} + \sum_{v : |C_v^{(0)}| \ge 1} (r_v^{(0)} - 1)\big) - c_{E_0}(A') \ge 0$.

2. **(Codimension–Column-Class Sandwich and Monotone Column-Class Growth):** Whenever $x_0 \notin A'$ and $E_0 \cap A' \ne \emptyset$ (in particular, for any $l' \in H \setminus T$ or proper superset $T' \supsetneq T$ in $H$ when $x_0 \in C_T^H \cap \Lambda_k$),
   $$1 \le c_{E_0}(A') \le d_{\ker}^{(0)}(x_0; A_T) - d_{\ker}^{(0)}(x_0; A_T \cap A') = r_0^{(0)} + \sum_{v : |C_v^{(0)}(x_0)| \ge 1} \big(r_v^{(0)} - 1\big) \le d_{\ker}(A_T) - d_{\ker}(A_T \cap A') = |\mathcal{V}_{\mathrm{nz}}(A_T \cap A')| - |\mathcal{V}_{\mathrm{nz}}(A_T)|.$$

3. **(Complete Disjointness of Non-Refining External Flats from $E_{\ker}^{(0)}(x_0)$):** For any family $H \subseteq [M]$ with $T \subseteq H$ and $x_0 \in C_T^H \cap \Lambda_k$, define the kernel-refining subset
   $$\mathrm{Ref}_H(A_T, x_0) := \Big\{l' \in H \setminus T : C_0^{(0)}(x_0) \not\subseteq C_0(A_{l'}) \text{ or } \exists v \in \mathcal{V}_{\mathrm{nz}}(A_T) \text{ such that } A_{l'} \text{ splits } C_v^{(0)}(x_0)\Big\} \subseteq \mathrm{Ref}_H(A_T) := \Big\{l' \in H \setminus T : |\mathcal{V}_{\mathrm{nz}}(A_{T \cup \{l'\}})| \ge |\mathcal{V}_{\mathrm{nz}}(A_T)| + 1\Big\}.$$
   Then every non-refining flat $l' \in (H \setminus T) \setminus \mathrm{Ref}_H(A_T, x_0)$ is $100\%$ disjoint from $E_{\ker}^{(0)}(x_0)$ ($E_{\ker}^{(0)}(x_0) \cap A_{l'} = \emptyset$).

## Description

Extends the column-class refinement law `S2760` from single even-swap cosets $x_0 + \mathrm{Even}(C)$ to the full upward zero-support kernel subflat $E_{\ker}^{(0)}(x_0) \subseteq A_T$. Shows that any external flat $A_{l'}$ ($l' \in H \setminus T$) missing $x_0$ that neither constrains $C_0^{(0)}(x_0)$ nor splits any non-zero column class $C_v^{(0)}(x_0)$ is completely disjoint from $E_{\ker}^{(0)}(x_0)$, and every unit of relative codimension $c_{E_0}(A_{T'}) \ge 1$ inside $E_{\ker}^{(0)}(x_0)$ strictly increases the number of non-zero column equivalence classes $|\mathcal{V}_{\mathrm{nz}}(A_{T'})|$ by at least $c_{E_0}(A_{T'})$.

## Evidence

Proved in `attacks/round31-argon/34-singleton-pinning-downward-cascade.md` (Section 1, Theorem 1.1) and verified across $1{,}200$ random intersections and $1{,}200$ non-refining flats in `scripts/r31_34_singleton_pinning_cascade_check.py`.

## History

- 2026-10-22: Created and proved in Round 31 Wave 3 by Agent 34.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R10.md`): Minor. Rank formula, sandwich and disjointness all check. Inclusion $\mathrm{Ref}_H(A_T,x_0)\subseteq\mathrm{Ref}_H(A_T)$ is unargued but follows from clause 2's class count. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: route 34 never cites S2568; the kernel subflat comes from S2761 and S2560.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
