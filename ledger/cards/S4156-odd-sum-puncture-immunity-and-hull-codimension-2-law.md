---
id: S4156
aliases: [S4156]
kind: theorem
title: Codimension-1 puncture immunity of odd affine sums and codimension-2 law on hulls of subsets of a punctured cell
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2841]
assumes: []
concludes: []
related: [S2842, S3800, S3801]
proofs: [attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#thm-31, attacks/round36-referee/referee-N12.md]
referees: [attacks/round36-referee/referee-N34.md]
superseded_by:
tags: [round36, Dicke, punctured-cell, codimension-1-immunity, sunflower-subflat, affine-hull]
lean:
statement_sha: 049d77a36f284085
---

## Statement

Let $A_T \subseteq \mathbb{F}_2^n$ be an affine flat, let $\{B_{l'}\}_{l' \in \mathcal{I}}$ ($B_{l'} = A_T \cap A_{l'} \subsetneq A_T$) be a family of proper subflat punctures of $A_T$, and let $\Omega_T := A_T \setminus \bigcup_{l' \in \mathcal{I}} B_{l'}$. Put $F_* := \operatorname{aff}_{\mathbb{F}_2}(\Omega_T)$ and $A_T^{(k)} := \operatorname{aff}_{\mathbb{F}_2}(A_T \cap \Lambda_k)$.
1. **(Codimension-1 puncture immunity):** For every puncture $B_{l'} = \{x \in A_T : \alpha_{l'}(x) = 0\}$ of codimension $1$ in $A_T$ ($\alpha_{l'} : A_T \to \mathbb{F}_2$ affine-linear), every $x \in \Omega_T$ satisfies $\alpha_{l'}(x) = 1$. Consequently, for every odd integer $m \ge 3$ and any $x_1, \dots, x_m \in \Omega_T$, the sum $y = x_1 + \dots + x_m \in A_T$ satisfies $\alpha_{l'}(y) = 1$, so $y \in A_T \setminus B_{l'}$.
2. **(Codimension-$\ge 2$ law on hulls):** For any non-empty subset $E \subseteq \Omega_T$ with affine hull $F_E := \operatorname{aff}_{\mathbb{F}_2}(E)$ one has $F_E \subseteq F_* \subseteq A_T$, and $F_E \subseteq F_* \cap A_T^{(k)}$ when $E \subseteq \Lambda_k$. Every odd-point affine sum of points in $E$ lies in $F_E$, and every $l' \in \mathcal{I}$ with $B_{l'} \cap F_E \ne \emptyset$ satisfies
   $$\operatorname{codim}_{F_E}\!\big(B_{l'} \cap F_E\big) \ge 2 \qquad \Big(\dim(B_{l'} \cap F_E) \le \min\big(\dim A_{l'},\; \dim F_E - 2\big) \text{ and } |B_{l'} \cap F_E| \le \frac{1}{4}|F_E|\Big).$$
3. **(Puncture caps on $p$-sunflower subflats):** For any $p$-sunflower $\{x_1, \dots, x_p\} \subseteq \Omega_T \cap \Lambda_k$ ($p \ge 3$) spanning $F_p = \operatorname{aff}_{\mathbb{F}_2}(x_1, \dots, x_p)$ (`S2841`), every $A_{l'}$ ($l' \in \mathcal{I}$) satisfies $|A_{l'} \cap F_p| = |A_{l'} \cap (F_p \setminus \Lambda_k)| \le \min(2^{p-3}, 2^{\dim A_{l'}})$:
   - at $p = 3$ ($\dim F_3 = 2$): $A_{l'} \cap F_3 \subseteq \{x_1 + x_2 + x_3\}$;
   - at $p = 4$ ($\dim F_4 = 3$, $4$ outside-layer points $y_1, \dots, y_4$): $|A_{l'} \cap \{y_1, y_2, y_3, y_4\}| \le 2$, and $\{y_i, y_j\} \subseteq A_{l'}$ only if $x_i + x_j \in \operatorname{dir}(A_{l'})$;
   - at $p = 5$ ($\dim F_5 = 4$, $11$ outside-layer points): $|A_{l'} \cap (F_5 \setminus \Lambda_k)| \le 4$.

## Description

Corrected form of S2842, one line changed. The sealed chain $F_E \subseteq F_* \subseteq A_T^{(k)}$ contains the false inclusion $F_* \subseteq A_T^{(k)}$: at $n = 2$, $k = 1$, $A_T = \mathbb{F}_2^2$ with the single puncture $\{00\}$, one has $F_* = \mathbb{F}_2^2$ and $A_T^{(1)} = \{01, 10\}$ (`attacks/round36-referee/referee-N12.md`). What is true is $F_E \subseteq F_* \cap A_T^{(k)}$ for $E$ in the layer. No proof used the false inclusion.

Clause 2 is also widened from $E \subseteq \Omega_T \cap \Lambda_k$ to any non-empty $E \subseteq \Omega_T$. The route's proof never uses the layer, and S3800 is the same argument for any set. Several users of S2842 already take $E = \Omega_T^\circ$ or an off-layer subset of it: S3165, S2964, S3866, S3868, S3861. This card covers them as written.

$A_T^{(k)}$ is defined here, so S2541 is not needed. The conclusions of clauses 1 and 3 are unchanged.

## Evidence

Route 28 Theorem 3.1. Clause 3 uses `S2841`(1) for $F_p \cap \Lambda_k = \{x_1, \dots, x_p\}$. Inclusion and clauses that stand: `attacks/round36-referee/referee-N12.md`, sections 2 and 4.

## History

- 2026-10-30 created in round 36 by agent Z8 as the corrected form of S2842.
- 2026-10-30 Created as corrected S2842: false inclusion removed, clause 2 widened to any non-empty subset of the cell; attacks/round36-referee/Z8-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N34.md`): Correct. Affine-functional parity, and a flat disjoint from $E$ has codimension $\ge 2$ in $\operatorname{aff}(E)$; clause 3 adds S2841(1). Corrected inclusion $F_E \subseteq F_* \cap A_T^{(k)}$ is immediate. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
