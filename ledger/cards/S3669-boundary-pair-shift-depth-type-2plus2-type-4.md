---
id: S3669
aliases: [S3669]
kind: lemma
title: Pair-shift depth bound on Type 2+2 and Type 4 slices with e_eff <= e_sh + 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3664]
assumes: []
concludes: []
related: [S3329]
proofs: [attacks/round35-repair/succ-04-note.md#sec-4, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-33]
referees: [attacks/round36-referee/referee-N73.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus2, type-4, boundary-shell]
lean:
statement_sha: 29399b0675c4ba86
---

## Statement

In the setting of S3664, let $b = (\zeta_1, \zeta_2)$ be realized with $e_{\mathrm{eff}}(b) \le e_{\mathrm{sh}} + 2$, and let $d \in K^4$ satisfy $c_{l_j} - d_{l_j} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for $j \le 4$. Put $D_{12} := d_{l_1} + \zeta_1 d_{l_2}$ and $D_{34} := d_{l_3} + \zeta_2 d_{l_4}$. Then $D_{12}, D_{34} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$, $D_{34} = 0$ if $d_{l_3} = d_{l_4} = 0$, and $\sum_{j=1}^4 d_{l_j}\tau_{l_j}(x) = D_{12}\tau_{l_1}(x) + D_{34}\tau_{l_3}(x)$ for every $x \in \Omega_{T,b}^\circ$.

## Description

Route 04 Theorem 3.3(2), successor of the depth part of S3329 clause 2. The hypothesis on $d$ holds for the shifts of S3670: $c_l - d_l \in \varpi^{-e_{\mathrm{sh}}}R$ on $H_{\ge e_{\mathrm{sh}}+3}$, and $d_l = 0$ with $c_l \in \varpi^{-(e_{\mathrm{sh}}+2)}R$ below.

Dropped from S3329 clause 2: the codimension-2 flat $A_{T,(b_1,b_2)}^{(2)}$ and the equality $A^{(2)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})) = \Omega_{T,(b_1,b_2)}^\circ$. The two parity equations do not distinguish $\zeta = +i$ from $\zeta = -i$, nor $\zeta = +1$ from $\zeta = -1$, so that flat can contain several atoms, and no zero-crosstalk statement follows. This card gives the coefficient depth and nothing about support.

Proof: $D_{12} = c_{12} - \bigl((c_{l_1} - d_{l_1}) + \zeta_1(c_{l_2} - d_{l_2})\bigr)$ and $c_{12} \in \varpi^{-e_{\mathrm{eff}}(b)}R$; the same for $D_{34}$. The 2-term formula is the definition of the slice.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 4.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3329 clause 2.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N73.md`): Correct. $D_{12} = c_{12} - ((c_{l_1}-d_{l_1}) + \zeta_1(c_{l_2}-d_{l_2}))$ with $c_{12} \in \varpi^{-e_{\mathrm{eff}}}R$; same for $D_{34}$; the 2-term formula is the slice definition. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
