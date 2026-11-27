---
id: S3668
aliases: [S3668]
kind: theorem
title: Unit-pivot shift identity on coupled Type 2+2 and Type 4 branches with e_eff >= e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2952, S3664, S3665]
assumes: []
concludes: []
related: [S3328, S3329, S3662]
proofs: [attacks/round35-repair/succ-04-note.md#sec-4, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-32]
referees: [attacks/round36-referee/referee-N73.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus2, type-4, shift-identity]
lean:
statement_sha: 2de68bf9bdd831fd
---

## Statement

In the setting of S3665, let $M := \varpi^{-e_{\mathrm{sh}}} R$ and for $d \in K^4$ put
$$L(d) := d_{l_3} + \zeta_2 d_{l_4} + \overline{\eta}(d_{l_1} + \zeta_1 d_{l_2}).$$
Then $\sum_{j=1}^4 d_{l_j}\tau_{l_j}(x) = L(d)\,\tau_{l_3}(x)$ for every $x \in \Omega_{T,b}^\circ$, and $L(d) = \tilde{c}_T - L(c - d)$. Consequently: if all four $c_{l_j} - d_{l_j}$ lie in $M$ then $L(d) \in M$; if $L(d) = 0$ and three of the four $c_{l_j} - d_{l_j}$ lie in $M$, then so does the fourth. Moreover, if $\zeta_1 = -1$ then $l_1 \not\equiv_{\mathrm{sh}} l_2$.

## Description

Route 04 Theorem 3.2(2), successor of S3328 clause 2. What failed in S3328: its second bullet takes "$b_1 = 1$", which in its labelling covers $\zeta_1 = +1$ as well as $\zeta_1 = -1$, and concludes that $l_1, l_2$ lie in distinct classes. This is true only at $\zeta_1 = -1$. At $\zeta_1 = +1$ the coefficient $c_{12}$ has depth $e_1 - 2$ regardless of $c_{l_1} - c_{l_2}$, so $l_1 \equiv_{\mathrm{sh}} l_2$ is compatible with a coupled branch. If moreover $l_3 \equiv_{\mathrm{sh}} l_4$, then on class-uniform $d$ the form is $(1 + \zeta_2)d_{\mathcal{C}(l_3)} + 2\overline{\eta}\,d_{\mathcal{C}(l_1)}$, which has no unit coefficient and admits no zero-loss pivot. Such a branch stays a residual; S3672 handles it by a rank-1 piece.

Proof: S3664 and S3665 give the phase relations; $L$ is $K$-linear with coefficients in $\mu_4$ and $L(c) = \tilde{c}_T \in M$. If $\zeta_1 = -1$ then $-v_\varpi(c_{l_1} - c_{l_2}) = e_{\mathrm{eff}} > e_{\mathrm{sh}}$ by S3664(2).

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 4.
- Route 04, Theorem 3.2(2) with equation (3.5): correct as written, restricted to $b_1 = 1$, $\zeta_{b_1} = -1$ for the upper-pair pivot.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3328.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N73.md`): Correct. Substitution from S3664 and S3665; $L(c) = \tilde{c}_T$; coefficients in $\mu_4$; final clause is S3664(2) with $e_1 \ge e_{\mathrm{sh}}+3$ so $\equiv_{\mathrm{sh}}$ is defined. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
