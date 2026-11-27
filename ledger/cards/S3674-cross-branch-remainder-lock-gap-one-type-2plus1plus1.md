---
id: S3674
aliases: [S3674]
kind: lemma
title: Cross-branch remainder lock at e_3 - e_4 = 1 on Type 2+1+1 deep 4-cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S3660, S3661]
assumes: []
concludes: []
related: [S3326, S3082]
proofs: [attacks/round35-repair/succ-04-note.md#sec-2]
referees: [attacks/round37-referee/referee-R27.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus1plus1, cross-branch-locking]
lean:
statement_sha: 62d49b53d5dfe1aa
---

## Statement

In the setting of S3661 let $\delta_{34} = 1$, let $\eta^* := \eta^*(\zeta)$, and suppose $T$ is realized on both $(\zeta, +i\eta^*)$ and $(\zeta, -i\eta^*)$. Then the two values of $\zeta_{34}$ from S3660 satisfy $\zeta_{34}(\zeta, -i\eta^*) = -i\,\zeta_{34}(\zeta, +i\eta^*)$, and
$$c_{l_3} + \overline{\eta^*}(c_{l_1} + \zeta c_{l_2}) \in \varpi^{-(e_{\mathrm{sh}}+1)} R.$$

## Description

Route 04 Lemma 1.3 with the sign fixed, the correct content of S3326. Not a successor of a refuted root: S3326 is `stated`. The route writes $c_{l_3} - \overline{\eta^*}(\dots)$, which has exact depth $e_3 - 2 \ge e_{\mathrm{sh}} + 2$, so its conclusion could never hold; the sign is $+$, and the quantity is $\tilde{c}_{123}(\zeta, \eta^*)$.

S3326 as sealed cannot be re-pointed: it assumes two branches on one cell with $\eta_{b'} = i\eta_b$, but S3661 shows the two lower branches of one cell at $\delta_{34} = 1$ have $\eta_{b'} = -\eta_b$. Its hypothesis is unsatisfiable on the corrected branch system. Its identity is a formal consequence of the two forms, and its $b''$ clause is covered by S3662 and S3672 for every realized branch.

Consequence: if the displayed element is not in $\varpi^{-(e_{\mathrm{sh}}+1)}R$, then each upper branch $\zeta$ of $T$ carries at most one lower branch.

Proof: at $\delta_{34} = 1$ the residues of $\varpi^{e_4}\tilde{c}_{123}(\zeta, \pm i\eta^*)$ are $\epsilon$ and $-i\epsilon$ for a sign $\epsilon$, which gives the relation between the $\zeta_{34}$. Subtracting the two instances of $\tilde{c}_{1234} \in \varpi^{-e_{\mathrm{sh}}}R$ gives $\overline{\zeta_{34}}(1 - i)(c_{l_3} + \overline{\eta^*}c_{12}) \in \varpi^{-e_{\mathrm{sh}}}R$, and $1 - i = -i\varpi$.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 2.

## History

- 2026-10-30 created in round 35 by agent succ-04, sign-corrected route Lemma 1.3.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R27.md`): Correct. Sign chain (G2), (F3), $\tilde c^+-i\tilde c^-=(1-i)(c_{l_3}+\overline{\eta^*}c_{12})$ all recomputed; both $\tilde c_{1234}^\pm\in M$ and $1-i=-i\varpi$ give the conclusion. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
