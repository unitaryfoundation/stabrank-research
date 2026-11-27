---
id: S3663
aliases: [S3663]
kind: lemma
title: Fourth-piece star collapse on Type 2+1+1 branches
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2952, S3660]
assumes: []
concludes: []
related: [S3323, S3084]
proofs: [attacks/round35-repair/succ-04-note.md#sec-1, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#prop-22]
referees: [attacks/round36-referee/referee-N73.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus1plus1, fourth-piece-star, shallow-congruence]
lean:
statement_sha: 7264c549c78e81a6
---

## Statement

In the setting of S3660, let $l_1, l_2, l_3$ and $(\zeta, \eta) \in \mu_4^2$ be fixed, and let $l_4 \ne l'_4$ be two pieces such that $T = \{l_1, l_2, l_3, l_4\}$ and $T' = \{l_1, l_2, l_3, l'_4\}$ both satisfy the valuation hypotheses of S3660 and are both realized on $(\zeta, \eta)$. Then $e_{l_4} = e_{l'_4}$, the two cells have the same $\zeta_{34}$, and $l_4 \equiv_{\mathrm{sh}} l'_4$ in the sense of S2952.

## Description

True core of S3323 clause 3 and of route Proposition 2.2(2). It is needed to extend a pivoted Type 2+1+1 branch to its whole fan-out star in S3671. Under the normalization the phase $\xi_{4,4'}$ of S3323 is $1$.

Proof: the scalar $\tilde{c}_{123}$ depends only on $(l_1, l_2, l_3, \zeta, \eta)$. S3660 gives $e_{l_4} = -v_\varpi(\tilde{c}_{123})$ and determines $\zeta_{34}$ from $\tilde{c}_{123}$. So $c_{l_4} - c_{l'_4} = \tilde{c}_{1234}(l_4) - \tilde{c}_{1234}(l'_4) \in \varpi^{-e_{\mathrm{sh}}} R$.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 1.

## History

- 2026-10-30 created in round 35 by agent succ-04, for the S3330 successor; replaces S3323 clause 3 in use.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N73.md`): Correct. $\tilde{c}_{123}$ is common; S3660 gives $e_{l_4} = -v_\varpi(\tilde{c}_{123})$, the same $\zeta_{34}$, and two elements $\tilde{c}_{1234}$ of $M$ whose difference is $c_{l_4} - c_{l'_4}$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
