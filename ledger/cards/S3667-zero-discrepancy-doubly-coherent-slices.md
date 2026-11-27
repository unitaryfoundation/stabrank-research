---
id: S3667
aliases: [S3667]
kind: lemma
title: Zero shift discrepancy on doubly coherent Type 2+2 and Type 4 slices
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2952, S3664]
assumes: []
concludes: []
related: [S3328, S3089]
proofs: [attacks/round35-repair/succ-04-note.md#sec-4, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-32]
referees: [attacks/round36-referee/referee-N21.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus2, type-4, congruence-class]
lean:
statement_sha: b10fc134b26b1c9e
---

## Statement

In the setting of S3664, let $b$ be realized with $e_{\mathrm{eff}}(b) \le e_{\mathrm{sh}}$, and let $d : H \to K$ be constant on each $\equiv_{\mathrm{sh}}$-class of $H_{\ge e_{\mathrm{sh}}+3}$ (S2952) and zero on $H \setminus H_{\ge e_{\mathrm{sh}}+3}$. Then $\sum_{j=1}^4 d_{l_j}\tau_{l_j}(x) = 0$ for every $x \in \Omega_{T,b}^\circ$.

## Description

Route 04 Theorem 3.2(1), successor of S3328 clause 1. S3328 phrased it through twisted class variables $d_{l'} = \overline{\xi_{l,l'}}d_l + \dots$ and asserted that $d_{l_1} + \zeta_1 d_{l_2} = c_{l_1} + \zeta_1 c_{l_2}$; in the normalized setting the shifts on a class are simply equal, and the two brackets vanish.

Proof: by S3664(2), $\zeta_1 = -1$ and $l_1 \equiv_{\mathrm{sh}} l_2$, so $d_{l_1}\tau_{l_1} + d_{l_2}\tau_{l_2} = (d_{l_1} - d_{l_2})\tau_{l_1} = 0$. If $e_3 \ge e_{\mathrm{sh}} + 3$ the same holds for the lower pair; if $e_3 \le e_{\mathrm{sh}} + 2$ then $d_{l_3} = d_{l_4} = 0$. Here $\zeta_2$ may be arbitrary: the route's label $(1,1)$ is correct only in the first case.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 4.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3328.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N21.md`): Correct. S3664(2) gives $\zeta_1 = -1$, $l_1 \equiv_{\mathrm{sh}} l_2$; lower pair cancels the same way if $e_3 \ge e_{\mathrm{sh}} + 3$, and has $d = 0$ otherwise. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
