---
id: S3660
aliases: [S3660]
kind: theorem
title: Phase and coefficient lock on Type 2+1+1 deep 4-cells at e_4 >= e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2680, S2940]
assumes: []
concludes: []
related: [S3320, S3089, S3321]
proofs: [attacks/round35-repair/succ-04-note.md#sec-1, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-11]
referees: [attacks/round36-referee/referee-N21.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus1plus1, phase-locking]
lean:
statement_sha: 4339c134ad7687bd
---

## Statement

In the $\varpi^3$-normalized setting of S2680 at shallow cutoff $e_{\mathrm{sh}} \ge 0$ (S2240), let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ with $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 3$, and let $\Omega_T^\circ := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ as in S2940. For $(\zeta, \eta) \in \mu_4^2$ put
$$\Omega_{T,(\zeta,\eta)}^\circ := \{x \in \Omega_T^\circ : \tau_{l_2}(x) = \zeta\tau_{l_1}(x),\ \tau_{l_3}(x) = \eta\tau_{l_1}(x)\}, \qquad \tilde{c}_{123} := c_{l_3} + \overline{\eta}(c_{l_1} + \zeta c_{l_2}).$$
If $\Omega_{T,(\zeta,\eta)}^\circ \ne \emptyset$ then $v_\varpi(c_{l_1} + \zeta c_{l_2}) = -e_3$ and $v_\varpi(\tilde{c}_{123}) = -e_4$, and, with $\zeta_{34} \in \mu_4$ the unique fourth root of unity such that $\varpi^{e_4}\tilde{c}_{123} \equiv -\zeta_{34} \pmod{\varpi^3 R}$, at every $x \in \Omega_{T,(\zeta,\eta)}^\circ$:
$$\tau_{l_4}(x) = \zeta_{34}\tau_{l_3}(x), \qquad \sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) = \tilde{c}_{1234}\,\tau_{l_4}(x), \qquad \tilde{c}_{1234} := c_{l_4} + \overline{\zeta_{34}}\,\tilde{c}_{123} \in \varpi^{-e_{\mathrm{sh}}} R.$$

## Description

Corrected form of route 04 Theorem 1.1, successor of S3320 (clauses 1-3). The slices over $(\zeta, \eta) \in \mu_4^2$ partition $\Omega_T^\circ$, so every point lies on exactly one; a non-empty slice is called a realized branch, and $\zeta_{34}$ is then a function of $(l_1, l_2, l_3, \zeta, \eta)$, independent of $x$ and of $l_4$.

What was wrong with S3320: its stage-1 condition "$v_1 \equiv -(1+i)u_{l_1} \pmod 2$" cannot hold for a unit $v_1$; its congruences are taken mod 2, where $\mu_4$ is not injective (and $\zeta_{34}u_{l_4} \equiv iw_b$ also carries a spurious factor $i$: the true relation is $\zeta_{34}u_{l_4} \equiv -w_b$ mod $\varpi^3$); and the exponent of $\varpi$ in its formula for $v_2$ has the wrong sign. The route works mod $\varpi^3$ with normalized coefficients, which is what this card does.

The route's own (1.4) and (1.10) also carry a conjugate each. The correct congruence is the one stated here, $\varpi^{e_4}\tilde{c}_{123} \equiv -\zeta_{34}$, so the proof pointer leads with the note. Proof: S2240(1) gives $\tilde{c}_{123}\tau_{l_3} + c_{l_4}\tau_{l_4} \in \varpi^{-e_{\mathrm{sh}}}R$ on the slice; the ultrametric inequality gives the two valuations; reduction mod $\varpi^3$ with the bijection $\mu_4 \to (R/\varpi^3 R)^\times$ of S2342(1) gives the lock.

Compare S3089(2), third bullet, which records a weaker form with a point outside $\Lambda_k$. Here no such point is needed.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 1 (proof), section 7 (route errors).
- `attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md`, Theorem 1.1, equations (1.1)-(1.11).

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3320.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N21.md`): Correct. S2240(1) and the ultrametric inequality give both valuations; reduction mod $\varpi^3$ gives $\tau_{l_4}\overline{\tau_{l_3}} \equiv -\varpi^{e_4}\tilde{c}_{123}$, the sealed congruence with no conjugate. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
