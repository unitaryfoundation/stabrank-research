---
id: S3665
aliases: [S3665]
kind: theorem
title: Inter-pair phase and coefficient lock on Type 2+2 and Type 4 branches with e_eff >= e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S3664]
assumes: []
concludes: []
related: [S3327]
proofs: [attacks/round35-repair/succ-04-note.md#sec-3, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-31]
referees: [attacks/round36-referee/referee-N21.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus2, type-4, phase-locking]
lean:
statement_sha: 0a6bf4cd5bbc6922
---

## Statement

In the setting of S3664, let $b = (\zeta_1, \zeta_2)$ be realized with $e_{\mathrm{eff}} := e_{\mathrm{eff}}(b) \ge e_{\mathrm{sh}} + 3$. Let $\omega_{12}, \omega_{34} \in \mu_4$ be defined by $\varpi^{e_{\mathrm{eff}}}c_{12} \equiv \omega_{12}$ and $\varpi^{e_{\mathrm{eff}}}c_{34} \equiv \omega_{34} \pmod{\varpi^3 R}$, and put $\eta := -\omega_{12}\overline{\omega_{34}}$. Then at every $x \in \Omega_{T,b}^\circ$:
$$\tau_{l_3}(x) = \eta\tau_{l_1}(x), \qquad \sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) = \tilde{c}_T\,\tau_{l_3}(x), \qquad \tilde{c}_T := c_{34} + \overline{\eta}c_{12} \in \varpi^{-e_{\mathrm{sh}}} R.$$

## Description

Route 04 Theorem 3.1(2), successor of the phase-lock part of S3327 clause 3. S3327 defined $\eta$ by a congruence mod 2, which does not determine a fourth root of unity, and with a spurious factor $i$ (the correct relation is $\eta u_{34} \equiv -u_{12}$ mod $\varpi^3$, for $c_{12} = \varpi^{-e_{\mathrm{eff}}}u_{12}$ and $c_{34} = \varpi^{-e_{\mathrm{eff}}}u_{34}$). The sub-branch split "$\eta^{(1)}, i\eta^{(1)}$ at $e_{\mathrm{eff}} = e_{\mathrm{sh}} + 3$" of S3327 does not occur: the lock mod $\varpi^3$ is valid as soon as $e_{\mathrm{eff}} - e_{\mathrm{sh}} \ge 3$.

Proof: both valuations equal $-e_{\mathrm{eff}}$ by S3664(2), so the two residues are defined. Multiply S3664(1) by $\varpi^{e_{\mathrm{eff}}}\overline{\tau_{l_1}(x)}$ and reduce mod $\varpi^3 R$; the bijection of S2342(1) gives the lock. Substituting $\tau_{l_1} = \overline{\eta}\tau_{l_3}$ gives the single-term formula, and $\tau_{l_3}(x)$ is a unit.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 3.
- Route 04, Theorem 3.1(2): correct as written.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3327.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N21.md`): Correct. S3664(2) makes both residues units; since $e_{\mathrm{eff}} - e_{\mathrm{sh}} \ge 3$, reduction of S3664(1) mod $\varpi^3$ locks $\tau_{l_3}\overline{\tau_{l_1}} = \eta$; substitution gives $\tilde{c}_T \in M$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
