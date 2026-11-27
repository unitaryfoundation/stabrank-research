---
id: S3924
aliases: [S3924]
kind: proposition
title: Cross-branch coefficient difference at gap 1 and leader congruence for a cell on both odd branches
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3750, S3923]
assumes: []
concludes: []
related: [S3082, S3926, S3930]
proofs: [attacks/round35-repair/W2-H-note.md#sec-2, attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md#thm-31]
referees: [attacks/round36-referee/referee-N20.md]
superseded_by:
tags: [2-adic, 3-cell, gap-one, cross-branch-locking, successor]
lean:
statement_sha: d0b90a783607a879
---

## Statement

In the setting of S3750, let $l_1,l_2,l_3,l_3'\in H_{\mathrm{deep}}$ be normalized, with $e_{l_1}=e_{l_2}=e_1$ and $e_{l_3}=e_{l_3'}=e_1-1\ge e_{\mathrm{sh}}+3$, and suppose $\Omega_{\{l_1,l_2,l_3\},i}\ne\emptyset$ and $\Omega_{\{l_1,l_2,l_3'\},-i}\ne\emptyset$. With $\eta(i)$ as in S3923,
$$c_{l_3}-c_{l_3'}\equiv i\,\overline{\eta(i)}\,\varpi\,(c_{l_1}-c_{l_2})\pmod{\varpi^{-e_{\mathrm{sh}}}R}.$$
In particular, if $l_3=l_3'$ then $c_{l_1}-c_{l_2}\in\varpi^{-(e_{\mathrm{sh}}+1)}R$.

## Description

Successor of S3082, stating route 40 Theorem 3.1(1) and the first conclusion of (2). Contrapositive (route Theorem 3.1(3)): if $-v_\varpi(c_{l_1}-c_{l_2})\ge e_{\mathrm{sh}}+2$, a gap-one 3-cell on the leader pair meets at most one of the two branches $\zeta=\pm i$.

What was wrong with S3082. The residue bullet of clause 3 is false: $c_1=c_2=\varpi^{-4}+1$, $c_3=\varpi c_1$, $e_{\mathrm{sh}}=0$ has $g_1=1$, $g_3=\varpi$. Clause 2 fails for a third piece that is not normalized mod $\varpi^3$: $c_3=\varpi^{-3}$, $c_3'=\varpi^{-3}(1+2i)$. Its proof sketch has a sign error, $+i\eta_3$ for $-i\eta_3$. See `attacks/round35-repair/referee-R14.md`.

What changed. All pieces are normalized mod $\varpi^3$, and the conclusion is a congruence of the $c_l$ with no residue decomposition.

Dropped. The route's "moreover $\epsilon_{12}=0$ and $r_{l_1}\equiv r_{l_2}\equiv r_{l_3}$": the leader congruence gives only $r_{l_1}-r_{l_2}\in\varpi^{e_3-e_{\mathrm{sh}}-3}R$, so at $e_3=e_{\mathrm{sh}}+3$ it gives nothing. For $e_3\ge e_{\mathrm{sh}}+4$ one has $\epsilon=0$.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 2.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3082.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N20.md`): Correct. Subtraction of the two S3750 locks recomputed with $\overline{\eta(-i)}=i\overline{\eta(i)}$; checked on an explicit example. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
