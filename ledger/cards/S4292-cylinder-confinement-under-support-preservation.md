---
id: S4292
aliases: [S4292]
kind: theorem
title: under support preservation of all Walsh slices, every piece of a deep two-strand lift lies in the cylinder over its flat
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0662, S1680, S3727]
assumes: []
concludes: []
related: [S3729, S3533, S1546, S1322]
proofs: [attacks/round36-referee/Y13-note.md, attacks/round35-repair/succ-14-note.md]
referees: [attacks/round36-referee/referee-N120.md]
superseded_by:
tags: [lossless-lifts, cylinder-support, two-strand-chain, round36]
lean:
statement_sha: 2c8967cfd0c369e8
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) of length $L\ge1$ with piece basis $\mathcal B$, rays $r_l$, $A_l=\mathrm{supp}\,r_l$ and $S_V=\bigcup_lA_l$. Let $c=\sum_lx_lr_l\in V\cap\mathbb Z[i]^{2^n}$ have depth $e^{\min}(V,c)=2L+\delta$, $\delta\in\{1,2\}$, and put $\gamma=c|_{N_0\times\{0\}}$. Let $\tilde t=\sum_l(x_l/\sigma_l)\tilde s_l\in\{0,1\}^{2^{n+k}}$ be a lift in $V$ ([[S1680]]) through a full-support stabilizer functional $\varphi$, with slices $s'_l(x,z)=\sigma_l^{-1}\sum_y\varphi(y)(-1)^{z\cdot y}\tilde s_l(x,y)$ and $b_z=\sum_lx_ls'_l(\cdot,z)$. Assume (S): $\mathrm{supp}(s'_l(\cdot,z))=A_l$ for all $l\in\mathcal B$ and all $z\in\mathbb F_2^k$. Then $\mathrm{supp}(\tilde s_l)\subseteq A_l\times\mathbb F_2^k$ for every $l\in\mathcal B$, with a non-empty fibre over every $x\in A_l$.

## Description

Successor of [[S3729]], which is refuted. The root derived (S) from the regimes (a), (b) through [[S2281]](2) and [[S2282]](2), both false: Example K of `attacks/round36-referee/referee-N72.md` has $s'_{B^0_a}(\cdot,1)=0$, and Example K3 of `attacks/round36-referee/Y13-note.md` moves even the root pair to level $1$. So the referee's remainder "stands for the root pair" also falls; only the non-vanishing of the root slices survives, in [[S4291]](1). Here (S) is a hypothesis, and the content is [[S3727]]. This card fixes the setting and the name (S) for [[S4293]], [[S4294]], [[S4295]].

## Evidence

`attacks/round36-referee/Y13-note.md` Section 6. Needs a referee.

## History

- 2026-10-31 created in round 36 by agent Y13 as successor of S3729.
- 2026-10-31 Successor of S3729. attacks/round36-referee/Y13-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N120.md`): Correct. (S) plus S3727 gives the cylinder; $\sigma_lr_l(x)\ne0$ gives non-empty fibres. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
