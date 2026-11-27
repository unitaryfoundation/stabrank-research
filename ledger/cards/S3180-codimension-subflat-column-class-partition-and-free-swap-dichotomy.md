---
id: S3180
aliases: [S3180]
kind: lemma
title: Codimension-c subflat column-class partition, symmetry-dimension identity, and free-cone versus swap-class dichotomy
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S1640, S2560, S2561, S2720]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2562, S2722, S2882]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-1]
referees: [attacks/round35-repair/referee-R18.md]
tags: [Dicke, coordinate-subcube, column-classes, symmetry-subgroup, codimension-bound, round31]
statement_sha: 8336e74372eb090d
---

## Statement

Let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}_{[n] \setminus S} \cong \mathbb{F}_2^{s_0}$ ($|S| = s_0 \ge 1$) be a coordinate subcube, and let $W = \{y \in \mathbb{F}_2^S : M_W y = b_W\} \subsetneq \mathcal{Q}$ be a proper affine subflat of dimension $d = \dim W = s_0 - c$ and relative codimension $c := \mathrm{codim}_{\mathcal{Q}}(W) = s_0 - d \ge 1$, where $M_W \in \mathbb{F}_2^{c \times s_0}$ has full row rank $c$. Let $C_0^{\mathcal{Q}}(W) := \{i \in S : M_W e_i = 0\}$ ($s_0^{\mathcal{Q}}(W) := |C_0^{\mathcal{Q}}(W)|$) and let $\{C_v^{\mathcal{Q}}(W)\}_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)}$ ($s_v^{\mathcal{Q}}(W) := |C_v^{\mathcal{Q}}(W)| \ge 1$, $q_{\mathrm{nz}}^{\mathcal{Q}}(W) := |\mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)|$, $s_{\max}^{\mathcal{Q}}(W) := \max_{v \ne 0} s_v^{\mathcal{Q}}(W)$, $d_{\mathrm{pair}}^{\mathcal{Q}}(W) := \sum_{v \ne 0}(s_v^{\mathcal{Q}}(W) - 1)$) be the non-empty non-zero column equivalence classes of $M_W$ inside $S$ ([[S2560]], [[S2720]]). Then:
1. **(Column-Class Count Cap, Exact Symmetry-Dimension Identity, and Quotient Code Dimension):** Every non-zero column vector $v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)$ lies in $\mathbb{F}_2^c \setminus \{0\}$ and $\mathrm{span}_{\mathbb{F}_2}(\mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)) = \mathbb{F}_2^c$, so
   $$c \le q_{\mathrm{nz}}^{\mathcal{Q}}(W) \le \min\!\big(s_0 - s_0^{\mathcal{Q}}(W),\; 2^c - 1\big).$$
   The coordinate-symmetry subgroup $G_{\mathrm{sym}}^{\mathcal{Q}}(W) := \mathbb{F}_2^{C_0^{\mathcal{Q}}(W)} \times \prod_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)} \mathrm{Even}(C_v^{\mathcal{Q}}(W)) \le \mathrm{dir}(W)$ ([[S2720]](1)) satisfies the exact dimension identity
   $$\dim G_{\mathrm{sym}}^{\mathcal{Q}}(W) = s_0^{\mathcal{Q}}(W) + d_{\mathrm{pair}}^{\mathcal{Q}}(W) = s_0 - q_{\mathrm{nz}}^{\mathcal{Q}}(W) \ge s_0 - (2^c - 1),$$
   and the distance-$\ge 3$ quotient code $\bar{W}_0 \cong \mathrm{dir}(W) / G_{\mathrm{sym}}^{\mathcal{Q}}(W) \subseteq \mathbb{F}_2^{q_{\mathrm{nz}}^{\mathcal{Q}}(W)}$ has dimension $d_{\mathrm{code}}^{\mathcal{Q}}(W) = q_{\mathrm{nz}}^{\mathcal{Q}}(W) - c \in [0,\, 2^c - 1 - c]$.
2. **(Free-Cone vs. Max-Swap-Class Pigeonhole Dichotomy):** Since $S = C_0^{\mathcal{Q}}(W) \sqcup \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}^{\mathcal{Q}}(W)} C_v^{\mathcal{Q}}(W)$ partitions $S$ into $1 + q_{\mathrm{nz}}^{\mathcal{Q}}(W) \le 2^c$ classes,
   $$s_0 \le s_0^{\mathcal{Q}}(W) + q_{\mathrm{nz}}^{\mathcal{Q}}(W)\, s_{\max}^{\mathcal{Q}}(W) \le s_0^{\mathcal{Q}}(W) + (2^c - 1)\, s_{\max}^{\mathcal{Q}}(W), \qquad \max\!\big(s_0^{\mathcal{Q}}(W),\; s_{\max}^{\mathcal{Q}}(W)\big) \ge \left\lceil \frac{s_0}{2^c} \right\rceil.$$
   Consequently, for every threshold $s_1 \in [0, s_0]$, either $s_0^{\mathcal{Q}}(W) \ge s_1$ (**Large Sub-Free-Cone**), or $s_0^{\mathcal{Q}}(W) \le s_1 - 1$ and $W$ possesses a non-zero column equivalence class $C_{v_*}^{\mathcal{Q}}(W) \subseteq S$ of size
   $$s_{\max}^{\mathcal{Q}}(W) = \big|C_{v_*}^{\mathcal{Q}}(W)\big| \ge \left\lceil \frac{s_0 - s_0^{\mathcal{Q}}(W)}{q_{\mathrm{nz}}^{\mathcal{Q}}(W)} \right\rceil \ge \left\lceil \frac{s_0 - s_1 + 1}{2^c - 1} \right\rceil.$$

## Description

Determines the exact column-class and symmetry structure of a proper subflat $W \subsetneq \mathcal{Q} \cong \mathbb{F}_2^{s_0}$ of relative codimension $c$: because its parity-check matrix $M_W \in \mathbb{F}_2^{c \times s_0}$ has only $c$ rows, $W$ has at most $2^c - 1$ non-zero column classes, its coordinate-symmetry subgroup $G_{\mathrm{sym}}^{\mathcal{Q}}(W)$ has dimension $s_0^{\mathcal{Q}}(W) + d_{\mathrm{pair}}^{\mathcal{Q}}(W) = s_0 - q_{\mathrm{nz}}^{\mathcal{Q}}(W) \ge s_0 - (2^c - 1)$, and any deficit in the sub-free-cone $s_0^{\mathcal{Q}}(W) < s_1$ forces a non-zero column class of size at least $\lceil (s_0 - s_1 + 1)/(2^c - 1)\rceil$.

## Evidence

Proved in `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` Section 1 (Lemma 1.1) and verified across 600 trials in `scripts/r31_45_subcube_self_reduction_check.py`.

## History

- 2026-10-22 created in round 31 wave 3 by Agent 45.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R18.md`): Correct. Linear algebra of $M_W$, the dimension identity, quotient code, and pigeonhole all verified line by line. |
- 2026-10-30 attacks/round35-repair/W3-B-report.md: not invoked; route 45 Lemma 1.1 is linear algebra of $M_W$ (R18), and the statement has no free-cone closure.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
