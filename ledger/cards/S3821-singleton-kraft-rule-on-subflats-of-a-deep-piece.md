---
id: S3821
aliases: [S3821]
kind: lemma
title: Kraft rule on any affine subflat of a deep piece
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240]
assumes: []
concludes: []
related: [S2706, S2568, S3822]
proofs: [attacks/round35-repair/W2-C-note.md#s3821]
referees: [attacks/round37-referee/referee-R06.md]
superseded_by:
tags: [Dicke, kraft-inequality, outside-layer-protrusion, successor]
lean:
statement_sha: 9610fdcc7ad9c0e1
---

## Statement

In the setting of [[S2240]], let $l\in H_{\mathrm{deep}}$ and let $Q\subseteq A_l$ be an affine subflat. Then, with terms for $Q\cap A_{l'}=\emptyset$ read as $0$,
$$\sum_{l'\in H_{\mathrm{deep}}\setminus\{l\}}2^{-\mathrm{codim}_Q(Q\cap A_{l'})}\ \ge\ 1-|L|\,2^{T_*-\dim Q}.$$

## Description

Carrier of the first bullets of [[S2706]], which are true as sealed but sit on a refuted card. No layer term is needed, because deep 1-cells are empty off $U_{\le T_*}$ on and off $\Lambda_k$ ([[S2240]](2)). So the sealed term $\binom{s}{k}2^{-s}$ can be dropped, and $T_*\ge2k$ is not needed. When $\dim Q\ge T_*+\lceil\log_2(8\max(1,|L|))\rceil$ the right side is at least $\frac78$.

The two subflats of the root are $Q_0(A_l)$ and $Q_{v,\mathrm{even}}(x_0)$ of [[S2568]]. [[S2240]](3) is the case $Q=A_l$.

No card uses [[S2706]].

## Evidence

Proof: `attacks/round35-repair/W2-C-note.md`, section S3821. Route 21 Theorem 5.1, first bullets.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2706.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R06.md`): Correct. S2240(2) covers $Q\setminus U_{\le T_*}$ by the $A_{l'}$; union bound with $\lvert Q\cap U_{\le T_*}\rvert\le\lvert L\rvert2^{T_*}$. No phase structure used. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
