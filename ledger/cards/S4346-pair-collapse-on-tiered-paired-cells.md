---
id: S4346
aliases: [S4346]
kind: proposition
title: Pair collapse on tiered 2+2+...+2 deep cells on all phase slices, with even top multiplicity of effective depths
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2342, S3920]
assumes: []
concludes: []
related: [S3332, S3664, S3848, S3688]
proofs: [attacks/round38-prove/P03-note.md#s4346]
referees: [attacks/round38-prove/referee-Q06.md]
superseded_by:
tags: [round38, even-cell-cascade, pair-reduction]
lean:
statement_sha: ed44777c690ec152
---

## Statement

In the setting of S3920 with $e_{\mathrm{sh}} := e_{\mathrm{cut}}$, $M := \varpi^{-e_{\mathrm{sh}}}R$, let $m \ge 2$ and $T = \{l_1, \dots, l_{2m}\} \subseteq H_{\mathrm{deep}}$ with $e_{l_{2r-1}} = e_{l_{2r}} =: e^{(r)}$ and $e^{(1)} > \dots > e^{(m)} \ge e_{\mathrm{sh}} + 3$. For $\zeta \in \mu_4^m$ let $\Omega_{T,\zeta} := \{x \notin U_{\le T_*} : J(x) = T,\ \tau_{l_{2r}}(x) = \zeta_r\tau_{l_{2r-1}}(x)\ \forall r\}$, $c^{(r)} := c_{l_{2r-1}} + \zeta_r c_{l_{2r}}$, and $f_r := -v_\varpi(c^{(r)})$, with $f_r = -\infty$ if $c^{(r)} = 0$. If $\Omega_{T,\zeta} \ne \emptyset$:

1. for every $x \in \Omega_{T,\zeta}$ and $d \in \mathbb{Q}(i)^{2m}$, $\sum_{j=1}^{2m} d_{l_j}\tau_{l_j}(x) = \sum_{r=1}^m(d_{l_{2r-1}} + \zeta_r d_{l_{2r}})\tau_{l_{2r-1}}(x)$, and $\sum_{r=1}^m c^{(r)}\tau_{l_{2r-1}}(x) \in M$;
2. $f_r = e^{(r)} - 1$, $e^{(r)} - 2$, or $f_r \le e^{(r)} - 3$, for $\zeta_r = \pm i$, $+1$, $-1$;
3. if $f := \max_r f_r > e_{\mathrm{sh}}$, then $\#\{r : f_r = f\}$ is even;
4. $\zeta_1 \in \{\pm 1\}$, and if $\zeta_1 = +1$ then $e^{(2)} = e^{(1)} - 1$ and $\zeta_2 \in \{\pm i\}$.

## Description

True core of S3332 clause 2 (Cascade Type B). The $4^m$ slices partition the cell; S3332 indexes by $\{1,2\}^m$, which misses slices. The sealed claim that the effective congruence is again of Type $(2+1+\dots+1)$ or $(2+2+\dots)$ is false. At $e_{\mathrm{sh}} = 0$, depths $12, 10, 8, 6$ doubled, $c_{l_{2r-1}} = \varpi^{-e^{(r)}}$, $c_{l_{2r}} = c_{l_{2r-1}} - \varpi^{-3}$, phases $\pm 1$, sum $4\varpi^{-3} \in R$, and S3688 realize four effective pieces of equal depth $3$. Only the parity of the top multiplicity survives, and for $m = 2$ this is S3664(2). S3848 treats the shallow case of the same cells.

Proof: 1 is the definition of the slice, and S2240(1). 2 is the expansion $c_a + \zeta c_b = \varpi^{-e}(1 + \zeta + \varpi^3(r_a + \zeta r_b))$. 3: scale by $\varpi^f$ and reduce modulo $\varpi$. 4 compares 2 with 3.

## Evidence

`attacks/round38-prove/P03-note.md`, sections S4346 and S3332.

## History

- 2026-10-31 created in round 38 by agent P03, true core of S3332 clause 2.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q06.md`): Correct. Clauses 1-2 are the slice definition and pair depths; clause 3 is reduction mod $\varpi$ after scaling by $\varpi^f$; clause 4 follows from $f_r \le e^{(r)} - 1$ with 3. Consistent with S3664 at $m = 2$. |
- 2026-10-31 attacks/round38-prove/P03-report.md: true core of S3332 clause 2.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
