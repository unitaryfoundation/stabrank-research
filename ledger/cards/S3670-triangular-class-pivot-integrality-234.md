---
id: S3670
aliases: [S3670]
kind: theorem
title: Triangular congruence-class pivots give shallow shifted coefficients on H at depth >= e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2940, S2952, S3660, S3662, S3665, S3668]
assumes: []
concludes: []
related: [S3330, S3085, S3086]
proofs: [attacks/round35-repair/succ-04-note.md#sec-5, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-41]
referees: [attacks/round36-referee/referee-N73.md]
superseded_by:
tags: [round35, unit-pivot, 234-hypergraph, forest-collapse, triangular-elimination]
lean:
statement_sha: f2ad101237f7fc65
---

## Statement

Fix $e_{\mathrm{sh}} \ge 0$, put $M := \varpi^{-e_{\mathrm{sh}}} R$, and let $\mathcal{V}$ be the set of $\equiv_{\mathrm{sh}}$-classes of $H_{\ge e_{\mathrm{sh}}+3}$ (S2952). A *pivot edge* $h$ is a cell $S_h \subseteq H_{\ge e_{\mathrm{sh}}+3}$ with a branch and a linear form $L_h$, of one of three kinds:

- $S_h = \{l_1, l_2, l_3\}$ with $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 3$, and $(\zeta, \eta) \in \mu_4^2$ with non-empty slice $\Omega_h^\circ := \{x \in \Omega_{S_h}^\circ : \tau_{l_2}(x) = \zeta\tau_{l_1}(x),\ \tau_{l_3}(x) = \eta\tau_{l_1}(x)\}$, and $L_h(d) := d_{l_3} + \overline{\eta}(d_{l_1} + \zeta d_{l_2})$;
- a realized branch of S3660, with $L_h$ the form of S3662;
- a realized branch of S3665, with $L_h$ the form of S3668.

Let $(h_1, \mathcal{C}_1), \dots, (h_r, \mathcal{C}_r)$ be a sequence of pivot edges and pairwise distinct classes in $\mathcal{V}$ such that for each $m$, the class $\mathcal{C}_m$ contains exactly one piece of $S_{h_m}$ and every other piece of $S_{h_m}$ lies in a class outside $\{\mathcal{C}_m, \dots, \mathcal{C}_r\}$. For each class $\mathcal{C} \notin \{\mathcal{C}_1, \dots, \mathcal{C}_r\}$ fix $l_0(\mathcal{C}) \in \mathcal{C}$. Then there is a unique $d : H_{\ge e_{\mathrm{sh}}+3} \to K$, constant on each class, with $d_u = c_{l_0(\mathcal{C})}$ for $u \in \mathcal{C} \notin \{\mathcal{C}_1, \dots, \mathcal{C}_r\}$ and $L_{h_m}(d) = 0$ for all $m$; and $c_l - d_l \in M$ for every $l \in H_{\ge e_{\mathrm{sh}}+3}$.

## Description

Corrected form of route 04 Theorem 4.1(1), first successor of S3330. What was wrong with S3330: it asks for $d_u \in \varpi^{-e_{\mathrm{sh}}}R$, but a shift that lowers the depth of a piece of depth $\ge e_{\mathrm{sh}} + 3$ must itself be deep, and root classes carry $d_u = c_{l_0(\mathcal{C})}$. Read literally, $d = 0$ satisfies its clause 1. Its hyperedges also carry no branch label, although the form $L$ depends on the branch. And its cyclomatic bound is a tautology (it defines $\beta_1$ as the quantity bounded); it has neither proof nor use, and is dropped.

Here the requirement is on $c - d$, the branch is part of the edge, and the triangular condition is explicit.

Proof: induction on $m$. Each form has coefficients in $\mu_4$ and $L_h(c) \in M$: for the first kind by S2240(1) on the slice, for the others by S3662 and S3668. So the equation at step $m$ determines the new class value by a unit, and $L_{h_m}(c - d) = L_{h_m}(c) \in M$ pushes membership in $M$ to the new class. No appeal to S3081 is needed for the first kind, since $(\zeta, \eta)$ are slice labels.

Zero-loss pivots cannot pivot on a class containing two pieces of a cell: see S3668 for the obstructed branches.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 5.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3330.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N73.md`): Correct. Triangular induction: unit coefficient gives existence and uniqueness; $L_h(c) \in M$ holds for all three kinds; $S_h \subseteq H_{\ge e_{\mathrm{sh}}+3}$ is automatic since $e_3 > e_{\mathrm{eff}}$ in kind 3. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
