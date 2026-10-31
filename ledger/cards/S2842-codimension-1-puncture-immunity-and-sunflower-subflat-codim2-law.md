---
id: S2842
aliases: [S2842]
kind: theorem
title: "Codimension-1 Puncture Immunity of Odd Affine Sums and Codimension-2 Law on Sunflower Subflats"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 28
uses: [S2841, S4101]
assumes: []
concludes: []
related: [S0351, S0622, S2108, S2149, S4156]
proofs: [attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#thm-31, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, punctured-cell, codimension-1-immunity, sunflower-subflat, affine-hull, round31]
superseded_by: S4156
statement_sha: 53d0b0c7bc53590c
---

## Statement

Let $A_T \subseteq \mathbb{F}_2^n$ be an affine flat, let $\{B_{l'}\}_{l' \in \mathcal{I}}$ ($B_{l'} = A_T \cap A_{l'} \subsetneq A_T$) be a family of proper subflat punctures of $A_T$, and let $\Omega_T := A_T \setminus \bigcup_{l' \in \mathcal{I}} B_{l'}$ be the punctured cell.
1. **(Codimension-1 Puncture Immunity of Odd-Point Affine Sums):** For every puncture $B_{l'} = \{x \in A_T : \alpha_{l'}(x) = 0\}$ of codimension $1$ in $A_T$ ($\alpha_{l'} : A_T \to \mathbb{F}_2$ affine-linear), every point $x \in \Omega_T$ satisfies $\alpha_{l'}(x) = 1$. Consequently, for every odd integer $m \ge 3$ (in particular $m = 3$ and $m = 5$) and any $x_1, \dots, x_m \in \Omega_T$, their affine sum $y = x_1 + \dots + x_m \in A_T$ satisfies
   $$\alpha_{l'}(x_1 + \dots + x_m) = \sum_{j=1}^m \alpha_{l'}(x_j) \equiv m \equiv 1 \pmod 2 \ne 0 \implies x_1 + \dots + x_m \in A_T \setminus B_{l'},$$
   automatically avoiding all codimension-1 punctures $B_{l'}$ of $A_T$ with zero loss.
2. **(Codimension-$\ge 2$ Puncture Law on Layer-Cell Hulls and Sunflower Subflats):** For any subset $E \subseteq \Omega_T \cap \Lambda_k$ with affine hull $F_E := \operatorname{aff}_{\mathbb{F}_2}(E) \subseteq F_* = \operatorname{aff}_{\mathbb{F}_2}(\Omega_T) \subseteq A_T^{(k)} \subseteq A_T$, every odd-point affine sum of points in $E$ lies in $F_E$, and every external puncture $l' \in \mathcal{I}$ with $B_{l'} \cap F_E \ne \emptyset$ satisfies
   $$\operatorname{codim}_{F_E}\!\big(B_{l'} \cap F_E\big) \ge 2 \qquad \Big(\dim(B_{l'} \cap F_E) \le \min\big(\dim A_{l'},\; \dim F_E - 2\big) \text{ and } |B_{l'} \cap F_E| \le \frac{1}{4}|F_E|\Big).$$
3. **(Explicit Puncture Caps on $p$-Sunflower Subflats $F_p$):** For any $p$-sunflower $\{x_1, \dots, x_p\} \subseteq \Omega_T \cap \Lambda_k$ ($p \ge 3$) spanning $F_p = \operatorname{aff}_{\mathbb{F}_2}(x_1, \dots, x_p)$ (`S2841`), every external flat $A_{l'}$ ($l' \in \mathcal{I}$) satisfies $|A_{l'} \cap F_p| = |A_{l'} \cap (F_p \setminus \Lambda_k)| \le \min(2^{p-3}, 2^{\dim A_{l'}})$:
   - At $p = 3$ ($\dim F_3 = 2$): $A_{l'} \cap F_3 \subseteq \{x_1 + x_2 + x_3\}$;
   - At $p = 4$ ($\dim F_4 = 3$, $4$ outside-layer points $y_1, y_2, y_3, y_4$): $|A_{l'} \cap \{y_1, y_2, y_3, y_4\}| \le 2$ (with equality $\{y_i, y_j\} \subseteq A_{l'}$ only if $x_i + x_j \in \operatorname{dir}(A_{l'})$);
   - At $p = 5$ ($\dim F_5 = 4$, $11$ outside-layer points): $|A_{l'} \cap (F_5 \setminus \Lambda_k)| \le 4$.

## Description

Proves that odd-point affine sums $x_1 + \dots + x_m$ ($m \equiv 1 \pmod 2$) of points in any punctured cell $\Omega_T$ are completely immune to codimension-1 hyperplane punctures $B_{l'} \subsetneq A_T$, because $A_T \setminus B_{l'} = \{\alpha_{l'} = 1\}$ is itself an affine hyperplane closed under odd-weight affine combinations over $\mathbb{F}_2$. Applied to the layer-cell hull $F_T^{(k)} = \operatorname{aff}_{\mathbb{F}_2}(\Omega_T \cap \Lambda_k)$ and to any $p$-sunflower subflat $F_p = \operatorname{aff}_{\mathbb{F}_2}(x_1, \dots, x_p)$, this forces every non-empty external puncture $B_{l'} \cap F_p$ to have codimension at least $2$ in $F_p$.

## Evidence

Proved in `attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md` Section 3 (Theorem 3.1).

## History

- 2026-10-22: Created in Round 31 Wave 2 (branch `argon`) by Agent 28.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: route 28 Thm 3.1 proves (2) directly, with no citation of S2484; S2483 is not in route 28.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N12.md`): Overclaimed. The three numbered conclusions hold. The sealed inclusion $\mathrm{aff}(\Omega_T)\subseteq A_T^{(k)}$ is unproved and false in general; nothing uses it. |
- 2026-10-30 Sealed inclusion $F_*\subseteq A_T^{(k)}$ is false, no conclusion uses it (attacks/round36-referee/referee-N12.md); corrected in S4156; attacks/round36-referee/Z8-report.md.
