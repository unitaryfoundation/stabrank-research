---
id: S3204
slug: codim1-peeling-into-ov4-and-sharpened-downward-cascade
title: Codimension-1 Hyperplane Peeling into Deeper Overlaps and Sharpened Downward Overlap Cascade
kind: theorem
status: refuted
priority: high
tags: [round-31, wave-3, codim1-peeling, downward-induction, multi-overlap, layer-cell-hull, grassmannian-slicing]
uses: [S0001, S0004, S0052, S0065, S2240, S2422, S2760, S2761, S2780, S2781, S2782, S2783, S2784, S2801, S2821, S2842, S3200, S3201, S3202, S3203]
related: [S0045, S0622, S2149, S3205, S3206]
proofs: [attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md]
scripts: [scripts/r31_46_grassmannian_ov4_elimination_verify.py]
created: 2026-10-22
date: 2026-10-22
superseded_by: S4022
statement_sha: f783192ea21221b4
---

## Statement

Let $n \ge 5$, let $A$ be a gap-free canonical hyperplane realization over $\mathbb{Q}(\zeta_8)$ with active exponent bound $k \ge 1$ (`S0052`), and let $T \subseteq H_{\mathrm{deep}}$ ($1 \le |T| \le 4$) be a realized deep cell with anchor $x_0 \in \Omega_T^\circ$.

Then:
1. **(Hull vs. Singleton-Pinned Codimension Dichotomy & Iterative Peeling into $\mathrm{Ov}_{|T|+s}$).**
   - On the Layer-Cell Hull $F_*(T)$, every active puncture $B^*_l = F_*(T) \cap A_l$ has codimension $c^*_l(T) \ge 2$ (`S2842(2)`), so **no** single puncture can cover $F_*(T) \setminus \{x_0\}$.
   - On the upward hull-pinned subflat $E := E_*^{(0)}(x_0) = F_*(T) \cap E^{(0)}(x_0)$ (`S2821`, or on $E_{\ker}^{(0)}(x_0)$), an active puncture $B^E_l = E \cap A_l$ may drop to relative codimension $c^E_l = 1$ (if $B^*_l$ has $c^*_l(T) \le r_*(T, x_0) + 1$). Let $l_1, \dots, l_s \in \mathcal{L}_{\mathrm{act}}(E)$ be $s \ge 1$ active punctures of relative codimension $c^E_{l_j} = 1$ in $E$ with linearly independent normals $\alpha_1, \dots, \alpha_s \in V_E^*$. Then the intersection
     $$
     B^E_{l_1, \dots, l_s} := \bigcap_{j=1}^s B^E_{l_j} = \{x \in E : \alpha_1(x - x_0) = \dots = \alpha_s(x - x_0) = 1\} \;\subseteq\; E \cap \bigcap_{j=1}^s A_{l_j} \;\subseteq\; \mathrm{Ov}_{|T|+s}(H) \setminus \Lambda_k
     $$
     is a non-empty affine subflat of codimension $s$ in $E$ ($\dim_{\mathbb{F}_2} B^E_{l_1, \dots, l_s} = \dim_{\mathbb{F}_2} E - s$) consisting **entirely of outside-$\Lambda_k$ points** ($B^E_{l_1, \dots, l_s} \cap \Lambda_k = \emptyset$).
   - Consequently, if $\dim_{\mathbb{F}_2} E \ge s + b^*(T \cup \{l_1, \dots, l_s\})$ and $\mathrm{Ov}_{|T|+s+1}(H_{\mathrm{deep}}) = \emptyset$, then $g_{T \cup \{l_1, \dots, l_s\}}^H$ cannot vanish identically on $B^E_{l_1, \dots, l_s}$ unless $P_{T \cup \{l_1, \dots, l_s\}}^{\ne 0}\big|_{B^E_{l_1, \dots, l_s}} \equiv 0$; and whenever a single point $y_0 \in B^E_{l_1, \dots, l_s}$ satisfies $P_{T \cup \{l_1, \dots, l_s\}}^{\ne 0}(y_0) = 1$, Chevalley-Warning forces at least $2^{\dim E - s - b^*(T \cup \{l_1, \dots, l_s\})} \ge 1$ outside-$\Lambda_k$ survivors on $B^E_{l_1, \dots, l_s}$, contradicting $\Lambda_k$-capture!
2. **(Sharpened Downward Overlap Elimination Cascade).** Combining `S2422` (`S2783(4)`) with the deep degree collapses $b_{\mathrm{deep}}^*(1) = 0$, $b_{\mathrm{deep}}^*(2) = 2$, $b_{\mathrm{deep}}^*(3) \le 3$ (`S3202`), and $b_{\mathrm{deep}}^*(4) \le 6$ (`S3203`), the cumulative degree overhead $\sum_{j=1}^{\mu_0} b_{\mathrm{deep}}^*(j)$ in the downward induction from $\mu_0 := \max\{|T| : T \subseteq H_{\mathrm{deep}},\, \Omega_T^\circ \ne \emptyset\} \in \{2, 3, 4\}$ is reduced from $(9, 18, 30)$ in `S2422` and $(2, 8, 17)$ in `S2783` down to:
   $$
   \sum_{j=1}^{\mu_0} b_{\mathrm{deep}}^*(j) \;\le\; \begin{cases}
   0 + 2 = 2, & \mu_0 = 2, \\
   0 + 2 + 3 = 5 \;\; (\text{or } 4 \text{ if } \delta \ge 2), & \mu_0 = 3, \\
   0 + 2 + 3 + 6 = 11 \;\; (\text{or } 9 \text{ if } \delta \ge 2), & \mu_0 = 4.
   \end{cases}
   $$
   In particular, for every terminal deep cell $T \in \binom{H_{\mathrm{deep}}}{\mu_0}$ with $\Omega_T^\circ \ne \emptyset$ and no active deeper punctures ($U_{\le T_*} \cap F_*(T) = \emptyset$):
   $$
   \dim_{\mathbb{F}_2} E_*^{(0)}(x_0) \;\le\; b_{\mathrm{deep}}^*(T), \qquad
   d_*(T) = \dim_{\mathbb{F}_2} F_*(T) \;\le\; r_*(T, x_0) + b_{\mathrm{deep}}^*(T) \;\le\; k - r_1 + b_{\mathrm{deep}}^*(T),
   $$
   and $|\Omega_T^\circ| \le \sum_{j=0}^{b_{\mathrm{deep}}^*(T)} \binom{d_*(T)}{j} + D_k(d_*(T))$.

## Proof

See Section 5 (Theorem 5.1) of `attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md`. Verified in `scripts/r31_46_grassmannian_ov4_elimination_verify.py` (Suite 5).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R19.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Wrong. Clause 1 "contradicting $\Lambda_k$-capture" is false: survivors may lie in $U_{\le T_*}$ (explicit decomposition). Clause 2 sums are right given the route's $b_{\mathrm{deep}}^*$; S2783(4) does not e
- 2026-10-30 attacks/round35-repair/W2-L-report.md: clause 1 bullet 3 is false; clause 2 sums rest on S3202, S3203 and on a nonexistent S2783(4); successors S4022, S4023.
