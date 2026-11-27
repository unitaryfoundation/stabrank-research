---
id: S3671
aliases: [S3671]
kind: theorem
title: Class-pivot shifts reproduce the layer indicator on 2-cells, pivoted slices, stars and coherent slices
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2952, S3662, S3663, S3667, S3668, S3670, S3660, S3664]
assumes: []
concludes: []
related: [S3330, S3080]
proofs: [attacks/round35-repair/succ-04-note.md#sec-5, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-41]
referees: [attacks/round36-referee/referee-N73.md]
superseded_by:
tags: [round35, unit-pivot, 234-hypergraph, forest-collapse, zero-discrepancy]
lean:
statement_sha: 1f9f8ec0abe34c74
---

## Statement

Let $d$ be as in S3670, extended by $d_l := 0$ on $H \setminus H_{\ge e_{\mathrm{sh}}+3}$, and put $\widetilde{G} := \sum_{l \in H}(c_l - d_l)s_l$. Then $\widetilde{G}(x) = \mathbf{1}_{\Lambda_k}(x)$ at every $x \notin U_{\le T_*}$ lying in one of:

1. a deep 2-cell $C_{\{l, l'\}}^{\mathrm{deep}}$;
2. the slice $\Omega_h^\circ$ of a pivot edge $h$ of S3670 such that the restriction of $L_h$ to class-constant vectors is a $K$-linear combination of the restrictions of $L_{h_1}, \dots, L_{h_r}$; in particular $\Omega_{h_m}^\circ$ for each $m$;
3. the slice on $(\zeta, \eta)$ of a cell $\{l_1, l_2, l_3, l'_4\}$ satisfying the hypotheses of S3660, when some $h_m$ is the branch $(\zeta, \eta)$ of a cell $\{l_1, l_2, l_3, l_4\}$ of S3660;
4. a slice of S3664 with $e_{\mathrm{eff}} \le e_{\mathrm{sh}}$.

## Description

Corrected form of route 04 Theorem 4.1(2b)-(2c), second successor of S3330. It carries the depth reduction of S3670 to pointwise equality with zero auxiliary flats.

Off $U_{\le T_*}$ one has $\widetilde{G}(x) - \mathbf{1}_{\Lambda_k}(x) = -\sum_{l \in H} d_l s_l(x)$, and only active pieces of $H_{\ge e_{\mathrm{sh}}+3}$ contribute. Item 1: S2342(2) gives a cancelling pair in one class, or both pieces lie below depth $e_{\mathrm{sh}} + 3$. Item 2: S3662 and S3668 reduce the sum to $L_h(d)$ times a phase. Item 3: S3663 gives the same $\zeta_{34}$ and $l_4 \equiv_{\mathrm{sh}} l'_4$, so the two forms agree on class-constant vectors. Item 4: S3667.

Dropped from the route: clause (2a), identity on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{e_{\mathrm{cut}}+2})$, since the route only cites S3080 and the relation of that locus to class-uniform shifts is not proved there; and the parenthesis on Type $2+1+1$ branches with $e_4 \in \{e_{\mathrm{cut}}+1, e_{\mathrm{cut}}+2\}$ under a pivoted top triple, which is vacuous (note, section 5). A tiered domino clause (S2953) is not included either.

This is a local statement: points outside the listed slices are not claimed. In particular it does not bound the residual locus.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 5.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3330.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N73.md`): Correct. Off $U_{\le T_*}$ the gap is $-\sum_{l \in H} d_l s_l(x)$. All four items reduce to deep active set exact, then S2342(2), span annihilation, S3663, S3667. |
- 2026-10-31 Per attacks/round36-referee/referee-N73.md, sealed items 3 and 4 name these cards, which are now reached only through S3663 and S3667.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
