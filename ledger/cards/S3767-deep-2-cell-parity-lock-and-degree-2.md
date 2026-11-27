---
id: S3767
aliases: [S3767]
kind: theorem
title: an active deep 2-cell has one parity sub-hull and full-hull degree at most 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2242, S3760, S3764]
related: [S2241, S2981, S3381]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21, attacks/round35-repair/recard-35-report.md#6-1]
referees: [attacks/round36-referee/referee-N19.md]
superseded_by:
tags: [project-b, parity-sub-hull, deep-cells]
statement_sha: ada8943bbbc5fcb6
---

## Statement

In the setting of [[S3760]], let $T=\{l_1,l_2\}$ be active with $c_{l_1},c_{l_2}\in\mathbb Q(i)$ and $e_1\ge1$. Then $e_2=e_1$, the function $\lambda_{l_1}\oplus\lambda_{l_2}$ is constant on $F_*(T)$, say equal to $b_{12}$, so $F_*(T)=F_*(T,b_{12})$, and $D_T^*\le2$.

## Description

Route 35 Theorem 2.1(3), first sentence. $e_2=e_1$ is the valuation tie forced by $c_{l_1}\tau_{l_1}(x)+c_{l_2}\tau_{l_2}(x)=1$ at $x\in\Omega_T^\circ$ (compare [[S2242]](1)). The degree bound is [[S3764]] at $m=2$ on the single sub-hull.

The route cites S2241 and S2242 for the parity constancy, but S2242(2) needs $e_1\ge3$ and S2241 does not state it. The constancy holds for every $e_1\ge1$ by reduction modulo $\varpi^2$ of $\varpi^{e_1}=w_1\tau_{l_1}(x)+w_2\tau_{l_2}(x)$ with $w_1,w_2\in R^\times$; the two lines are in section 6.1 of the report. The review recorded the same out-of-range citation at S3381.

The sealed S2981 states $D_T^*\le3$ here and gives no parity statement. This card is the route's sharper form.

## Evidence

- `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(3), proof at line 165.
- `attacks/round35-repair/recard-35-report.md`, section 6.1.

## History

- 2026-10-30 created in round 35 by agent recard-35; replaces the citation of S2242(2) out of range by a direct check.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N19.md`): Correct. Valuation tie is direct. The route's parity citation is out of range at $e_1\le2$, but report 6.1 proves constancy mod $\varpi^2$ for every $e_1\ge1$; I rechecked it. S3764 at $m=2$ gives the degree. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
