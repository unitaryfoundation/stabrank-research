---
id: S3673
aliases: [S3673]
kind: theorem
title: Layer indicator is constant on full-web slices of deep 4-cell branches at e_sh = 0
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S3660, S3665]
assumes: []
concludes: []
related: [S3322, S3328, S3333, S3083]
proofs: [attacks/round35-repair/succ-04-note.md#sec-6, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-21]
referees: [attacks/round37-referee/referee-R27.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, mixed-layer-extinction]
lean:
statement_sha: 424b02ef07414944
---

## Statement

Set $e_{\mathrm{sh}} = 0$. Let $(T, b)$ be a realized branch of S3660 (put $l_* := l_4$, $\tilde{c} := \tilde{c}_{1234}$) or of S3665 (put $l_* := l_3$, $\tilde{c} := \tilde{c}_T$), and let $\Omega_{T,b}^H := \Omega_{T,b}^\circ \setminus \bigcup_{l \in H \setminus T} A_l$. Then $\mathbf{1}_{\Lambda_k}(x) = \tilde{c}\,\tau_{l_*}(x)$ and $\mathbf{1}_{\Lambda_k}(x) = |\tilde{c}|$ for every $x \in \Omega_{T,b}^H$. So $\Omega_{T,b}^H$ never meets both $\Lambda_k$ and its complement; and if it lies in $\Lambda_k$, then all four phases $\tau_{l_j}$ are constant on it.

## Description

Route 04 Theorem 2.1 and Theorem 3.2(3): the true core of S3322, and the 4-cell part of S3333 item 1. Not a successor of a refuted root; it is recorded because S3322 cannot be re-pointed as sealed (its $c_0(x)$ is undefined and S2953 has no $\varpi^3$ periodicity), while this statement has a complete proof and the 4-cell mixed-layer remarks in S3335-S3337 refer to it.

Proof: at $x \in \Omega_{T,b}^H$ no piece of $L$ or of $H \setminus T$ is active, so the decomposition reads $\mathbf{1}_{\Lambda_k}(x) = \sum_j c_{l_j}\tau_{l_j}(x)$, and S3660 or S3665 collapses the sum. Take absolute values. If the value is $1$ then $\tau_{l_*}(x) = \tilde{c}^{-1}$ is constant, and the branch relations fix the other three phases.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 6.

## History

- 2026-10-30 created in round 35 by agent succ-04, true core of S3322 and of route Theorem 3.2(3).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R27.md`): Correct. At $x\in\Omega_{T,b}^H$ only pieces of $T$ are active; S3660 or S3665 collapses the sum; taking moduli and the branch relations give every clause. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
