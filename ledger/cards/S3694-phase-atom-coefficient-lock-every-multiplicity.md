---
id: S3694
aliases: [S3694]
kind: lemma
title: Phase-atom coefficient lock at every multiplicity
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240]
assumes: []
concludes: []
related: [S3346, S3347, S3356]
proofs: [attacks/round35-repair/succ-05b-note.md]
referees: [attacks/round37-referee/referee-R18.md]
superseded_by:
tags: [gaussian-integers, coefficient-lock, phase-atom, round35]
lean:
statement_sha: 55fca1e945ac4239
---

## Statement

In the setting of [[S2240]], let $m \ge 1$, let $T = \{l_1, \dots, l_m\} \subseteq H_{\mathrm{deep}}$, put $e_j := -v_\varpi(c_{l_j})$ and $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$, let $\boldsymbol{\zeta} \in \mu_4^m$ with $\zeta_1 = 1$, and let
$$
Q_T(\boldsymbol{\zeta}) := \bigl\{x \in A_T : \tau_{l_j}(x) \equiv \zeta_j \tau_{l_1}(x) \pmod{\varpi^{e_j - e_{\mathrm{sh}}} R} \text{ for all } j\bigr\}.
$$
If $\Omega_T^\circ \cap Q_T(\boldsymbol{\zeta}) \ne \emptyset$, then $\sum_{j=1}^m \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$.

## Description

Successor of clause 1 of refuted S3356: an atom failing the $m$-term lock carries no point of the pure $m$-cell. That clause was true for $m \in \{2, 3, 4\}$; its other clauses were not, and the card leaned on S3351 and S3353. The statement here has no depth floor and needs only [[S2240]](1).

Proof: at a point $x$ of the intersection, $\sum_j c_{l_j} \tau_{l_j}(x) = \tau_{l_1}(x) \sum_j \zeta_j c_{l_j} + \sum_j c_{l_j}(\tau_{l_j}(x) - \zeta_j \tau_{l_1}(x))$. The left side lies in $\varpi^{-e_{\mathrm{sh}}} R$ by [[S2240]](1), the last sum by the definition of $Q_T(\boldsymbol{\zeta})$, and $\tau_{l_1}(x)$ is a unit.

This supplies the parenthetical "holds automatically" of [[S3346]](4), the phantom half of S3350(2), S3353 (Regime II) and S3355(1), and the first half of the isotropic bullet of S3357(2). The exact atom $\{\tau_{l_j} = \zeta_j \tau_{l_1}\}$ is contained in $Q_T(\boldsymbol{\zeta})$. [[S3346]] takes this lock as its hypothesis and derives the leapfrog.

## Evidence

`attacks/round35-repair/succ-05b-note.md`, section 6.

## History

- 2026-10-30 created in round 35 by agent succ-05b, as successor of S3356 clause 1.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R18.md`): Correct. Three-term identity at a point of the intersection, S2240(1), and the defining congruence of $Q_T$. No normalization or depth floor is used; $m=1$ gives S2240(2). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
