---
id: S3886
aliases: [S3886]
kind: theorem
title: Incremental block congruences inherited on a subflat give slicing for block rank at most 3
status: proved
priority: high
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0047, S0052, S0100, S0183, S2342, S2880, S3881, S3797]
assumes: []
concludes: []
related: [S3027, S3024, S3885]
proofs: [attacks/round35-repair/W2-F-note.md#sec-3, attacks/round35-repair/W2-F-note.md#sec-1]
referees: []
superseded_by:
tags: [round35, dicke, telescoping-tree, outer-coset-inheritance, incremental-block]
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
