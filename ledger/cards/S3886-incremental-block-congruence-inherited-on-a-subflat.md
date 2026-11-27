---
id: S3886
aliases: [S3886]
kind: theorem
title: Incremental block congruences inherited on a subflat give slicing for block rank at most 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S0100, S2342, S2880, S3881, S3797, S4170, S4220]
assumes: []
concludes: []
related: [S3027, S3024, S3885]
proofs: [attacks/round35-repair/W2-F-note.md#sec-3, attacks/round35-repair/W2-F-note.md#sec-1]
referees: [attacks/round36-referee/referee-N78.md]
superseded_by:
tags: [round35, Dicke, telescoping-tree, outer-coset-inheritance, incremental-block]
lean:
statement_sha: bb2619b627ea77b4
---

## Statement

In the setting and notation of [[S3797]] and [[S2880]] ($T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$), let $F_v \subseteq \mathbb{F}_2^n$ be an affine flat with $\dim F_v > T_*$, and suppose $F_{\mathrm{full}}^{\mathrm{deep}}(F_v) = \bigsqcup_{i=1}^p \Delta F_i$ where each block $\Delta F_i$ comes with a flat $F_{w_i} \supseteq F_v$ such that $F_{w_i} \subseteq A_l$ for all $l \in \Delta F_i$ and $\Delta g_i(x) := \sum_{l \in \Delta F_i} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F_{w_i}$. Put $\Delta \rho_i := \dim_{\mathbb{Q}(i)} \operatorname{span}\{\tau_l|_{F_{w_i}} : l \in \Delta F_i\}$. Then $g_{\mathrm{full}, F_v}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F_v$, and if either all $\Delta \rho_i \le 2$, or all $\Delta \rho_i \le 3$ and $\dim F_v \ge T_* + 3$, then
$$|F_v \cap \Lambda_k| \le |L(F_v)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k).$$

## Description

Successor of the second bullet of S3027(1), with the threshold formula in $a_{\mathrm{full}}(\Delta \rho_i)$ dropped. The route cites S3024(2), which gives slicing only for $\Delta \rho_i \le 3$; for $\Delta \rho_i \ge 4$ depth $a_{\mathrm{full}}$ may need subflat rays (S3023 note), and the sealed parenthetical did not match the formula ($a_{\mathrm{full}}(3) = 2$ gives $T_*$, not $T_* + 3$). Only the parenthetical thresholds are proved, and they are what this card states.

Every tree edge is an inclusion, so on a telescoping tree the hypothesis can be checked at the ancestors $w_i$, across inner and outer edges alike. The first bullet of S3027(1) is S3021(3) read on tree nodes and needs no card.

Proof: the congruence restricts, and restriction does not raise rank. Each block is expanded on $F_v$ as in S3881, and the closure on $F_v$ finishes.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, sections 1 and 3.
- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 5.1(1) and Theorem 3.2(2).
- `attacks/round35-repair/referee-R12.md`, S3027 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, corrected form of S3027(1).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation only; the congruence is a hypothesis.
- 2026-10-30 Setting of S2880, $k\ge2$: closure on $F_v$ needs only S4170(1); attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N78.md`): Correct. Restriction and additivity give the congruence; blocks expand exactly on $F_v$ into kind (A) rays (two ratio values, or route 05 case (c), codimension $\le1$); Lemma 1.1 closes with no accumulation in $p$. |
- 2026-10-31 Per attacks/round36-referee/referee-N78.md, S0001 is listed and never invoked; the softer suggestions on S3881 and S3783 are not part of this edit.
- 2026-10-31 Edge S0183 re-pointed to S4220: a block of rank 3 needs depth at most 2 on rays of codimension at most 2; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
