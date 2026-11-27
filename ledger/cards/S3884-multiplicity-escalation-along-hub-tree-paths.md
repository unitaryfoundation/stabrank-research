---
id: S3884
aliases: [S3884]
kind: lemma
title: Deep multiplicity escalation along root-to-node paths of an intersection hub tree
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2880, S3797]
assumes: []
concludes: []
related: [S3026, S3883, S3885]
proofs: [attacks/round35-repair/W2-F-note.md#sec-2, attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md#sec-4]
referees: [attacks/round37-referee/referee-R02.md]
superseded_by:
tags: [round35, Dicke, recursive-hub-tree, multiplicity-escalation]
lean:
statement_sha: 1138aa7e272909e3
---

## Statement

Let $\mathcal{H}$, $F_u$, $\Delta_3(F_u)$ be as in [[S3883]], without its slicing hypothesis. Put $F_{\mathrm{prop}}^{\mathrm{deep}}(F_{\mathrm{root}}) := H_{\mathrm{deep}}$, and suppose every non-root $u$ with parent $p(u)$ has $F_u = F_{p(u)} \cap \bigcap_{l \in T_u} A_l$ for a set $T_u \subseteq F_{\mathrm{prop}}^{\mathrm{deep}}(F_{p(u)})$ of size $r_u \ge 2$. For a node $u$ at tree depth $m \ge 1$ with root-to-$u$ path $u_0, u_1, \dots, u_m = u$,
$$s_{\mathrm{full}}^{\mathrm{deep}}(F_u) := \big|F_{\mathrm{full}}^{\mathrm{deep}}(F_u)\big| \ge \sum_{j=1}^m r_{u_j} \ge 2m$$
and
$$\Delta_3(F_u) \subseteq \Big(F_u \cap \operatorname{Ov}_{s_{\mathrm{full}}^{\mathrm{deep}}(F_u) + 3}(H_{\mathrm{deep}})\Big) \setminus U_{\le T_*}(F_u) \subseteq \operatorname{Ov}_{3 + \sum_{j=1}^m r_{u_j}}(H_{\mathrm{deep}}) \setminus U_{\le T_*}(F_u).$$

## Description

Successor of clause (2) of S3026, which is correct. The card states it for non-root nodes: at the root the convention $F_{\mathrm{prop}}^{\mathrm{deep}}(F_{\mathrm{root}}) = H_{\mathrm{deep}}$ makes the first inclusion fail if a deep piece has $A_l = \mathbb{F}_2^n$, and nothing uses that case. No regularity of the nodes is needed.

Proof: each $T_{u_j}$ is new at step $j$, since it lies in the proper sector of the parent. A point of $\Delta_3(F_u)$ lies in three proper pieces and in the whole full sector.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 2.
- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 4.2(2).

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3026(2).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation only.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R02.md`): Correct. $T_{u_j}$ lies in the parent's proper sector, so it is new at each step. A point of $\Delta_3$ lies in three proper pieces and every full piece, disjoint sets. Root excluded. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
