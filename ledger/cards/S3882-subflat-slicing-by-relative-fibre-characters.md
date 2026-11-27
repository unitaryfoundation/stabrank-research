---
id: S3882
aliases: [S3882]
kind: theorem
title: Subflat slicing inequality by relative-fibre characters for full-support rank at most 8
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0047, S0100, S0425, S2162, S2342, S2620, S2880, S3797, S4070, S4170, S4243]
assumes: []
concludes: []
related: [S3023, S3881, S3885]
proofs: [attacks/round35-repair/W2-F-note.md#sec-1, attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md#sec-3]
referees: [attacks/round36-referee/referee-N32.md]
superseded_by:
tags: [round35, Dicke, subflat-closure, relative-fibre, ax-mceliece]
lean:
statement_sha: b05e9b825ff8f3ef
---

## Statement

In the setting and notation of [[S3797]] and [[S2880]] with $k \ge 3$ and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d > T_*$ with $F_{\mathrm{full}}^{\mathrm{deep}}(F) \ne \emptyset$ and $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F$. Let $\rho := \dim_{\mathbb{Q}(i)} \operatorname{span}\{\tau_l|_F : l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)\} \le 8$, let $r_{\lambda, \mathrm{rel}}$ be the relative linear-part rank of this family on $F$ ([[S2620]]), and set $a_{\mathrm{char}}^{\mathbb{R}}(1) = 0$, $a_{\mathrm{char}}^{\mathbb{R}}(2) = a_{\mathrm{char}}^{\mathbb{R}}(3) = 2$, $a_{\mathrm{char}}^{\mathbb{R}}(4) = a_{\mathrm{char}}^{\mathbb{R}}(5) = a_{\mathrm{char}}^{\mathbb{R}}(6) = 4$, $a_{\mathrm{char}}^{\mathbb{R}}(7) = a_{\mathrm{char}}^{\mathbb{R}}(8) = 6$. If
$$d \ge r_{\lambda, \mathrm{rel}} + a_N - 1 + \left\lceil \frac{k}{2}\big(e_{\mathrm{sh}} + a_{\mathrm{char}}^{\mathbb{R}}(\rho) + 3\big) \right\rceil,$$
then
$$|F \cap \Lambda_k| \le h_{F \cap \Lambda_k}(k) \le |L(F)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k) \le |L(F)| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \setminus U_{\le T_*}(F)}(k).$$

## Description

Successor of clause (2c) of S3023. The only change is the hypothesis $k \ge 3$: the threshold is one below the proof of S0052, and integrality of valuations rescues it only for $k \ge 3$ (R12).

Proof: on the mod-2 fibres $F_a$ of the relative linear parts, of dimension $d - r_{\lambda, \mathrm{rel}}$, S2900(1) makes the problem real; S0425, S2162(3), S2221(2) expand $g_{\mathrm{full}, F}^{\mathrm{deep}}|_{F_a}$ into full-support rays on $F_a$ of depth $\le e_{\mathrm{sh}} + a_{\mathrm{char}}^{\mathbb{R}}(\rho)$. The closure on $F$ finishes (note, Lemma 1.1, kind (B)).

This card replaces S3023(2b) as well. Clause (2b) used $a_{\max}$, which measures subflat rays, against a threshold for full-support rays (R12, $\rho = 4$ example). The fibre regime has full-support rays on every fibre, for every $\rho \le 8$, at the cost of $r_{\lambda, \mathrm{rel}}$ in the threshold.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 1.
- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 3.1(2c).
- `attacks/round35-repair/referee-R12.md`, S3023 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3023(2c).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation only; the congruence is a hypothesis.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: the step cites S2900(1), now S4070; fibre-supported rays need no lift.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N32.md`): Minor. Closure, kinds (A), (B) and the S2880 transfer check at $k\ge3$. Sealed S0425, S2221(2) bound only $a_{\max}$; full-support rays come from their proofs. Repaired in Notes. |
- 2026-10-30 $k\ge3$: its closure on $F$ needs only S4170(1); attacks/round36-referee/Y1-report.md.
- 2026-10-31 Uses the rank-8 character form, now sealed in S4243(2), which is what attacks/round36-referee/referee-N32.md repaired; attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
