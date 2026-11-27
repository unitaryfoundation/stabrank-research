---
id: S3764
aliases: [S3764]
kind: proposition
title: nonvanishing indicator on a parity sub-hull has degree at most 2(m-1)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3760, S3761, S3762]
related: [S2620, S2981, S2983, S2985]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N19.md]
superseded_by:
tags: [project-b, parity-sub-hull, reed-muller]
statement_sha: 7e450562dc5cf84e
---

## Statement

In the setting of [[S3762]], $P_T^{\ne0}|_{F_*(T,a)}$ is a function of the tuple $(\hat q_{12},\dots,\hat q_{1m})$, and $D_T^*(a)\le2(m-1)$.

## Description

Route 35 Theorem 2.1(1) with $r^*_{\lambda,\mathrm{rel}}(T,a)=0$ (and Theorem 4.1(3), first bullet). By [[S3762]] the value of $\overline{\tau_{l_1}}g_T^H$ at $x$ is determined by the tuple; expand the resulting Boolean function of $m-1$ bits and substitute the quadratics $\hat q_{1j}$.

What the route proves on the full hull is the weaker $D_T^*\le3(m-1)$, from S2620(1) on the flat $F_*(T)$ (Theorem 1.1(1)(b)). No separate card is needed for that bound. The sealed $D_T^*\le3m-4$ of S2981 is not in the route; it is S3775, with a proof of its own.

## Evidence

`attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(1) (line 130), Theorem 4.1(3) (line 247).

## History

- 2026-10-30 created in round 35 by agent recard-35, successor of the first degree bound in S2981(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N19.md`): Correct. By S3762 nonvanishing is a function of the tuple. A Boolean function of $m-1$ bits has degree at most $m-1$; substituting quadratics gives $2(m-1)$. Route line 247. $m=1$ gives the constant 1. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
