---
id: S3769
aliases: [S3769]
kind: proposition
title: an active deep 3-cell has at most two parity sub-hulls and full-hull degree at most 5
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S3760, S2621]
related: [S2981, S3382, S4080]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21, attacks/round35-repair/recard-35-report.md#6-1]
referees: [attacks/round36-referee/referee-N45.md]
superseded_by:
tags: [project-b, deep-cells, parity-sub-hull]
statement_sha: 329d78ef4d731fda
---

## Statement

In the setting of [[S3760]], let $T=\{l_1,l_2,l_3\}$ be active with $c_{l_j}\in\mathbb Q(i)$ and $e_1=e_2>e_3\ge1$. Then $\lambda_{l_1}\oplus\lambda_{l_2}$ is constant on $F_*(T)$, so $\Omega_T^\circ$ has at most two nonempty parity strata, and $D_T^*\le5$.

## Description

Route 35 Theorem 2.1(4), first bullet. The depth pattern is the only one an active cell with all depths $\ge1$ can have ([[S2401]](1)). Constancy of the leader-pair parity is [[S2801]](1), whose in-layer set contains $\Omega_T^\circ$ of [[S3760]]; section 6.1 of the report checks it directly on $\Omega_T^\circ$, since S2801's card and the route use the symbol for different sets. It passes from the set to the hull. Then $r^*_{\lambda,\mathrm{rel}}\le1$ on $F_*(T)$, and [[S2620]](1) gives $D_T^*\le2\cdot2+1$.

The sealed S2981 states $D_T^*\le5$ for every 3-cell with $e_1\ge2$ and $D_T^*\le3m-4$ for all $m$. This card is what the route proves. The extension to all active cells is S3775.

## Evidence

`attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(4), line 145, proof line 167.

## History

- 2026-10-30 created in round 35 by agent recard-35.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2801(1) replaced by the proof in attacks/round35-repair/recard-35-report.md section 6.1, from S2621(1) on the in-layer $\Omega_T^\circ$.
- 2026-10-30 attacks/round36-referee/Z1-report.md: depth pattern, now S4080(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N45.md`): Correct. Congruence mod $\varpi^2$ locks $\lambda_{l_1}\oplus\lambda_{l_2}$ on $\Omega_T^\circ$, hence on the hull; then $r_{\lambda,\mathrm{rel}}\le1$ and S2620(1) gives $4+1$. |
- 2026-10-30 Round 36 referee N45: S4080 never invoked, the hierarchy is a hypothesis; moved to related. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
