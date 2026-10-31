---
id: S2760
aliases: [S2760]
kind: lemma
title: "Exact column-class refinement law and codimension-refinement sandwich on even-swap cosets"
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S1640, S2560]
assumes: []
concludes: []
related: [S2761, S2762, S2763, S2766]
proofs: [attacks/round31-argon/24-swap-pair-subcube-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N09.md]
tags: [dicke, affine-flats, even-swap-coset, column-classes, refinement-law, codimension]
statement_sha: 1de313a7e61a55dd
---

## Statement

Let $C \subseteq [n]$ be a coordinate subset of size $s = |C| \ge 2$, let $x_0 \in \mathbb{F}_2^n$, and let $E := x_0 + \mathrm{Even}(C)$ be the $(s-1)$-dimensional even-swap coset through $x_0$. Let $A' = \{x \in \mathbb{F}_2^n : M' x = b'\}$ be any affine flat ($M' \in \mathbb{F}_2^{c' \times n}$) with column vectors $m'_i := M' e_i \in \mathbb{F}_2^{c'}$ ($i \in [n]$), and let
$$C = C_1 \sqcup C_2 \sqcup \dots \sqcup C_r$$
be the partition of $C$ into the equivalence classes of $i \sim_{A'} j \iff m'_i = m'_j \iff e_i + e_j \in \mathrm{dir}(A')$, with $r \ge 1$ pairwise distinct column vectors $w_1, \dots, w_r \in \mathbb{F}_2^{c'}$ ($m'_i = w_a$ for all $i \in C_a$). Suppose $E \cap A' \ne \emptyset$ and pick $y_0 \in E \cap A'$. Then:

1. **(Exact Relative Codimension Formula):** $E \cap A' = y_0 + (\mathrm{Even}(C) \cap \mathrm{dir}(A'))$ is an affine subflat of $E$ whose relative codimension $c_E(A') := \operatorname{codim}_E(E \cap A') = (s - 1) - \dim(E \cap A')$ equals the affine dimension of $\{w_1, \dots, w_r\}$ in $\mathbb{F}_2^{c'}$:
   $$c_E(A') = \dim_{\mathbb{F}_2} \mathrm{aff}\{w_1, \dots, w_r\} = \operatorname{rank}_{\mathbb{F}_2}\big\{w_a + w_r : 1 \le a \le r - 1\big\}.$$
   Moreover, $\bigoplus_{a=1}^r \mathrm{Even}(C_a) \subseteq \mathrm{Even}(C) \cap \mathrm{dir}(A')$ with quotient dimension $(r - 1) - c_E(A') \ge 0$.

2. **(Zero-Codimension Rigidity and Disjointness of Non-Splitting Flats):**
   $$c_E(A') = 0 \iff E \subseteq A' \iff r = 1 \text{ and } x_0 \in A'.$$
   Whenever $r = 1$ (so $C$ lies inside a single column class of $A'$), $\mathrm{Even}(C) \subseteq \mathrm{dir}(A')$, so either $x_0 \in A'$ and $E \subseteq A'$, or $x_0 \notin A'$ and $E \cap A' = \emptyset$.

3. **(Codimension–Refinement Sandwich and Hyperplane Dichotomy):** Whenever $c_E(A') \ge 1$ ($\emptyset \ne E \cap A' \subsetneq E$), the number of refined column subclasses $r$ of $C$ satisfies
   $$c_E(A') + 1 \le r \le 2^{c_E(A')}, \qquad \text{or equivalently} \qquad \lceil \log_2 r \rceil \le c_E(A') \le r - 1.$$
   In particular, $c_E(A') = 1$ if and only if $r = 2$, in which case $C = C_1 \sqcup C_2$ splits into two non-empty subclasses and $E \cap A' = y_0 + (\mathrm{Even}(C_1) \oplus \mathrm{Even}(C_2))$.

4. **(Multi-Class Extension to $E_{\mathrm{pair}}(x_0) = x_0 + V_{\mathrm{pair}}(A_T)$):** Let $A_T = \bigcap_{l \in T} A_l$ have non-zero column classes $\{C_v(A_T)\}_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)}$ and $V_{\mathrm{pair}}(A_T) = \bigoplus_{v \ne 0} \mathrm{Even}(C_v(A_T))$ of dimension $d_{\mathrm{pair}}(A_T) = \sum_{v \ne 0}(s_v(A_T) - 1)$. If $A'$ partitions each $C_v(A_T)$ into $r_v \ge 1$ subclasses, then on $E_{\mathrm{pair}}(x_0) := x_0 + V_{\mathrm{pair}}(A_T) \subseteq A_T$:
   - If $E_{\mathrm{pair}}(x_0) \cap A' \ne \emptyset$, its relative codimension satisfies $c_{E_{\mathrm{pair}}}(A') \le \sum_{v \in \mathcal{V}_{\mathrm{nz}}(A_T)} (r_v - 1)$.
   - If $x_0 \notin A'$ and $E_{\mathrm{pair}}(x_0) \cap A' \ne \emptyset$, then $1 \le c_{E_{\mathrm{pair}}}(A') \le \sum_{v \ne 0}(r_v - 1)$, so $A'$ strictly splits at least one non-zero column class $C_v(A_T)$ ($r_v \ge 2$); if $x_0 \notin A'$ and $r_v = 1$ for all $v \ne 0$, then $E_{\mathrm{pair}}(x_0) \cap A' = \emptyset$.

## Description

Establishes the exact linear-algebraic correspondence between subflat slicing of an even-swap coset $E = x_0 + \mathrm{Even}(C)$ and the refinement of the coordinate class $C$ into column equivalence classes $C_1 \sqcup \dots \sqcup C_r$. In particular, any flat $A'$ missing $x_0$ that does not split $C$ is completely disjoint from $E$, and any flat slicing $E$ in codimension $c \ge 1$ must split $C$ into $r \in [c + 1, 2^c]$ strictly smaller column subclasses.

## Evidence

Proved in `attacks/round31-argon/24-swap-pair-subcube-protrusion.md` (Section 1, Lemma 1.1) and verified across $1{,}500$ random instances in `scripts/r31_24_swap_protrusion_check.py`.

## History

- 2026-10-22 created and proved in round 31 by Agent 24.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N09.md`): Minor. All four clauses proved. Slips: clause 2's disjointness alternative lies outside the standing hypothesis $E\cap A'\ne\emptyset$; clause 4's containment needs $x_0\in A_T$, which the header does not state. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: S2568 is listed but never invoked (attacks/round36-referee/referee-N09.md).
- 2026-10-30 N09 uses correction: S0001, S2140, S2568 are never invoked; attacks/round36-referee/Z6-report.md.
