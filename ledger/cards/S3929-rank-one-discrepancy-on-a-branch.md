---
id: S3929
aliases: [S3929]
kind: lemma
title: The discrepancy of an admissible shift on a 3-cell branch is a single stabilizer term of depth at most e_cut+2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3750, S3920, S3927]
assumes: []
concludes: []
related: [S3087, S3085, S3086, S2802]
proofs: [attacks/round35-repair/W2-H-note.md#sec-4, attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md#thm-81]
referees: [attacks/round36-referee/referee-N20.md]
superseded_by:
tags: [2-adic, 3-cell, rank-one, zero-crosstalk, successor]
lean:
statement_sha: 38979c6dcf9babe4
---

## Statement

In the setting of S3920, let $d$ be admissible and $(T,\zeta)$ a branch, $T=\{l_1,l_2,l_3\}$. If $e_{l_3}\ge e_{\mathrm{cut}}+3$, let $\eta$ be as in S3750 at $e_{\mathrm{sh}}=e_{\mathrm{cut}}$ and put $\gamma_{T,\zeta}(d):=\bar\eta(d_{l_1}+\zeta d_{l_2})+d_{l_3}$, $\sigma_{T,\zeta}:=\tau_{l_3}$. If $e_{l_3}\le e_{\mathrm{cut}}+2$, put $\gamma_{T,\zeta}(d):=d_{l_1}+\zeta d_{l_2}$, $\sigma_{T,\zeta}:=\tau_{l_1}$. Then
$$\Delta_d(x)=\gamma_{T,\zeta}(d)\,\sigma_{T,\zeta}(x)\quad\forall x\in\Omega_{T,\zeta},\qquad\gamma_{T,\zeta}(d)\in\varpi^{-(e_{\mathrm{cut}}+2)}R,$$
and $\gamma_{T,\zeta}(d)\in\varpi^{-e_{\mathrm{cut}}}R$ when $e_{l_3}\ge e_{\mathrm{cut}}+3$.

## Description

Successor of S3087 clause 1, stating route 40 Theorem 8.1(1). The discrepancy of a shift on a branch has rank one, in the deep case by the phase locks of S3750 and on the boundary shells because $d_{l_3}=0$.

The sealed S3087 assumes the slice $\Omega_{T,b}^\circ$ is itself a flat. That is unnecessary: the identity is needed on $\Omega_{T,\zeta}$ only, and the correction is then supported on the hull. S3931 deals with what the correction does elsewhere on the hull.

$\gamma=0$ means zero discrepancy on the whole branch; otherwise the discrepancy vanishes nowhere on it. For the shifts of S3085, S3086 (sign reversed), $\gamma=0$ is the tree-pivoted case.

Proof. On $\Omega_{T,\zeta}$, $J(x)=T$, so $\Delta_d=\sum_jd_{l_j}\tau_{l_j}$. Deep case: substitute $\tau_{l_1}=\bar\eta\tau_{l_3}$, $\tau_{l_2}=\zeta\bar\eta\tau_{l_3}$; and $\gamma=\tilde c-(\bar\eta(\tilde c_{l_1}+\zeta\tilde c_{l_2})+\tilde c_{l_3})$. Boundary case: $d_{l_3}=0$, and $\gamma=(c_{l_1}+\zeta c_{l_2})-(\tilde c_{l_1}+\zeta\tilde c_{l_2})$ has depth $\le e_{l_3}$ by S3927.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 4.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3087 clause 1.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N20.md`): Correct. $d=0$ off $H_{\mathrm{top}}$ reduces $\Delta_d$ to $T$; deep case by S3750 and (b), boundary case by (a) and S3927. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
