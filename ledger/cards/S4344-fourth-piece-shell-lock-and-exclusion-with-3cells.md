---
id: S4344
aliases: [S4344]
kind: proposition
title: Fourth-piece shell lock on all branches of a top triple, and exclusion of pure 3-cell and 4-cell on the primary branch
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2240, S2342, S3750, S3920]
assumes: []
concludes: []
related: [S3323, S3660, S3661, S3663, S3928]
proofs: [attacks/round38-prove/P03-note.md#s4344]
referees: [attacks/round38-prove/referee-Q05.md]
superseded_by:
tags: [round38, unit-pivot, 4-cell, type-2plus1plus1, shell-lock]
lean:
statement_sha: c8da0ddd9d665bd7
---

## Statement

In the setting of S3920 with $e_{\mathrm{sh}} := e_{\mathrm{cut}}$, $M := \varpi^{-e_{\mathrm{sh}}}R$, let $l_1 \ne l_2$ and $l_3$ lie in $H_{\mathrm{deep}}$ with $e_{l_1} = e_{l_2} > e_3 := e_{l_3} \ge e_{\mathrm{sh}} + 3$, and let $\zeta \in \mu_4$ with $v_\varpi(c_{12}) = -e_3$, where $c_{12} := c_{l_1} + \zeta c_{l_2}$. Let $\eta^* \in \mu_4$ with $\varpi^{e_3}c_{12} \equiv -\eta^* \pmod{\varpi^3 R}$, and put $\tilde{c}(\eta) := c_{l_3} + \overline{\eta}c_{12}$ for $\eta \in \mu_4$. For $l_4 \in H_{\mathrm{deep}}$ with $e_{l_4} < e_3$ put
$$\Omega(l_4, \eta) := \{x \notin U_{\le T_*} : J(x) = \{l_1, l_2, l_3, l_4\},\ \tau_{l_2}(x) = \zeta\tau_{l_1}(x),\ \tau_{l_3}(x) = \eta\tau_{l_1}(x)\}.$$

1. $v_\varpi(\tilde{c}(\eta^*)) \ge 3 - e_3$, $v_\varpi(\tilde{c}(-\eta^*)) = 2 - e_3$, and $v_\varpi(\tilde{c}(\pm i\eta^*)) = 1 - e_3$.
2. If $\Omega(l_4, \eta) \ne \emptyset$ then $e_{l_4} = -v_\varpi(\tilde{c}(\eta))$.
3. If $\Omega_{\{l_1,l_2,l_3\},\zeta} \ne \emptyset$ (S3750), then $\tilde{c}(\eta^*) \in M$, and $\Omega(l_4, \eta^*) = \emptyset$ for every $l_4$ as above.

## Description

Successor of S3323 clauses 1 and 2. Clause 3 of S3323 is S3663. On the primary root $\eta^*$ a fourth piece has depth $-v_\varpi(\tilde{c}(\eta^*))$; on $-\eta^*$ it has depth $e_3 - 2$; on $\pm i\eta^*$ it has depth $e_3 - 1$. This holds for every $e_{l_4} \ge e_{\mathrm{sh}} + 1$, which S3661 does not cover. Clause 3 says: a pure 3-cell on $\zeta$ and a 4-cell on $(\zeta, \eta^*)$ cannot both be realized. So if $\tilde{c}(\eta^*) \notin M$ there is no pure 3-cell on $\zeta$.

What was wrong with S3323. Its congruence $\eta u_{l_3} \equiv iv_{b_1} \pmod 2$ selects the class $\{\pm i\eta^*\}$, not $\eta^*$. The correct relation is modulo $\varpi^3$, with no factor $i$. Read literally, clause 1b is false: three pieces with phases $(1, i, -1)$, $c = (\varpi^{-4}, \varpi^{-4}, \varpi^{-3} - 1)$ and singletons off $\Lambda_k$ put all of $\Lambda_k$ on a branch that 1b says has no layer point. Clause 1a concludes "realized" from a condition on coefficients; the flats may be disjoint. Here it runs the other way, as the review asks.

Proof: $\varpi^{e_3}\tilde{c}(\eta) \equiv 1 - \overline{\eta}\eta^* \pmod{\varpi^3}$ gives 1. S2240(1) on $\Omega(l_4, \eta)$ reads $\tilde{c}(\eta)\tau_{l_3}(x) + c_{l_4}\tau_{l_4}(x) \in M$ with $v_\varpi(c_{l_4}) < -e_{\mathrm{sh}}$, which gives 2. S3750 identifies its $\eta$ with $\eta^*$ and gives $\tilde{c}(\eta^*) \in M$, which with 2 gives 3.

## Evidence

`attacks/round38-prove/P03-note.md`, sections S4344 and S3323.

## History

- 2026-10-31 created in round 38 by agent P03, successor of S3323.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q05.md`): Correct. Reduction modulo $\varpi^3$ gives clause 1; the ultrametric inequality on S2240(1) gives clause 2, vacuously at $\tilde c=0$; S3750's $\eta$ is $\eta^*$, which gives clause 3. |
- 2026-10-31 attacks/round38-prove/P03-report.md: successor of S3323 clauses 1, 2.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
