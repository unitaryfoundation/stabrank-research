---
id: S2109
aliases: [S2109]
kind: theorem
title: the single-flat log law S2107 and the non-flat exact-region bound S2108 imply the cell-closure log law S1908
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0710, S2100, S2101]
assumes: [S2107, S2108]
concludes: [S1908]
related: [S0131, S0425, S1100, S1726, S2161, S2162, S2163, S2221, S2260, S2261]
proofs: [attacks/round30-structure/22-cell-closure.md]
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md, attacks/round36-referee/referee-N50.md]
superseded_by:
tags: [reduction, cells, multiplicity, single-flat, log-law, round30]
statement_sha: 149ae18bf149a371
---

## Statement

If [[S2107]] and [[S2108]] hold, then [[S1908]] holds for every $\mu\ge1$: for every stabilizer basis $B=\{\tau_l\mathbf 1_{A_l}\}_{l\le M}$ of $V$ of multiplicity $\mu$, $\varpi^{2\lceil\log_2\mu\rceil}L_V\subseteq L_S(V^{\rm cell})$. Conversely, [[S1908]] implies [[S2107]].

## Description

By [[S2101]](ii), $r(V,V^{\rm cell})\le\max\big(\max_{T\ \text{non-flat}}\epsilon_T(V),\max_{T\ \text{flat}}a_{\max}(V_T)\big)$. For each flat cell $T$, $V_T$ is a single-flat span of dimension $\rho_T\le|T|\le\mu$, so [[S2107]] gives $a_{\max}(V_T)\le2\lceil\log_2\rho_T\rceil\le2\lceil\log_2\mu\rceil$. For each realised non-flat cell $T$, [[S2108]] gives $\epsilon_T(V)\le2\lceil\log_2\mu\rceil$. Thus $r(V,V^{\rm cell})\le2\lceil\log_2\mu\rceil$, which is [[S1908]]. Conversely, if $V$ is spanned by $M$ independent Clifford phases on a single flat $A$, then $\mu=M$ and $V^{\rm cell}=V$, so [[S1908]] gives $a_{\max}(V)=r(V,V^{\rm cell})\le2\lceil\log_2M\rceil$, which is [[S2107]].

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 1.4 (Theorem 1.6) and Section 4.3 (Theorem 4.5(1)).

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.5): reduction (L1)+(L2) => S1908 verified. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N50.md`): Correct. S2101(ii) with S2107 on flat cells, S2108 on non-flat cells; converse takes a single-flat basis, where $V^{\rm cell}=V$, $\mu=M$. |
- 2026-10-31 The forward implication is vacuous now that S2108 is refuted, per `attacks/round36-referee/Y8-report.md`.
- 2026-11-27 archived (ledger cleanup): [[S2108]] is refuted, so this reduction no longer bears on an open card.
