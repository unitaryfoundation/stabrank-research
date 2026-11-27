---
id: S3022
aliases: [S3022]
kind: theorem
title: Iterated phantom-hub stepping-stone chain and forced zero-sum termination on heavy intersection flats
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2620, S2621, S2882, S3020, S4119, S4160]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S4162]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: [attacks/round35-repair/referee-R12.md]
tags: [Dicke, stepping-stone-chain, phantom-hub, core-refinement, telescoping-split, round31]
statement_sha: 7230b044ca7f2621
---

## Statement

Let $F_0 \subseteq \mathbb{F}_2^n$ be an affine flat with $s_0 := |F_{\mathrm{full}}^H(F_0)| \ge 1$, fix $\mu_{\max} \ge s_0$, and define the sharpened cumulative codimension budget
$$\mathrm{Codim}_{\max}^*(s_0, \mu_{\max}) := \sum_{s = s_0}^{\mu_{\max} - 1} \big(\psi_*(s) + \lceil\log_2 M\rceil + 1\big), \qquad \psi_*(s) = \min\!\Big(3(s - 1),\; \big\lceil 12\sqrt{s\log_2(2s)} \big\rceil\Big).$$
Assume $\dim F_0 > T_* + \mathrm{Codim}_{\max}^*(s_0, \mu_{\max}) + \psi_*(\mu_{\max}) + \lceil\log_2 M\rceil + 2$ and $2^{T_* - 1} > D_k(\dim F_0)$. Then:
1. **(Stepping-Stone Chain to a Zero-Sum Phantom Hub or $\ge \mu_{\max}$ Full-Support Accumulation):** Starting at $F_0$ and repeatedly setting $F_{i+1} := F_i \cap A_{l'_{i+1}}$ via Branch B of [[S3020]](2) whenever $g_{\mathrm{full}, F_i}^H \not\equiv 0$ and $s_i := |F_{\mathrm{full}}^H(F_i)| < \mu_{\max}$ produces a chain $F_0 \supsetneq F_1 \supsetneq \dots \supsetneq F_r$ ($0 \le r \le \mu_{\max} - s_0$) that either:
   - **(a) Terminates at a Zero-Sum Phantom Hub $F^{\mathrm{phan}} = F_r$:** $g_{\mathrm{full}, F_r}^H(x) = 0$ identically for all $x \in F_r$, with $s_r = |F_{\mathrm{full}}^H(F_r)| \ge s_0 + r$, $\mathrm{codim}_{F_0}(F_r) \le \mathrm{Codim}_{\max}^*(s_0, s_r)$, and $\dim F_r > T_*$, on which [[S3021]] applies with zero threshold increase in $T_*$; or
   - **(b) Accumulates $\ge \mu_{\max}$ Full-Support High Flats:** reaches a subflat $F_r$ of dimension $\dim F_r \ge \dim F_0 - \mathrm{Codim}_{\max}^*(s_0, \mu_{\max}) > T_*$ on which $|F_{\mathrm{full}}^H(F_r)| \ge \mu_{\max}$ (and if $\operatorname{Ov}_{\mu_{\max}}(H) \setminus U_{\le T_*} = \emptyset$, Outcome (a) is forced unconditionally).
2. **(Bidirectional Action of Telescoping Stepping-Stone Splits $F_i = F_{i+1} \sqcup \bigsqcup_{j=1}^{m_{i+1}} F_{i, j}$):** At any step $i$ where $F_i$ splits along $F_{i+1} = F_i \cap A_{l'_{i+1}}$ of relative codimension $m_{i+1} = \mathrm{codim}_{F_i}(F_{i+1}) \le \psi_*(s_i) + \lceil\log_2 M\rceil + 1$ into $F_{i+1}$ and its $m_{i+1}$ telescoping outer coset subflats $F_{i, 1}, \dots, F_{i, m_{i+1}} \subseteq F_i \setminus A_{l'_{i+1}}$ ([[S2881]]), on the inner child $F_{i+1}$ we have $|F_{\mathrm{full}}^H(F_{i+1})| \ge s_i + 1$, while on **every** outer coset child $F_{i, j}$ ($1 \le j \le m_{i+1}$), $F_{\mathrm{full}}^H(F_{i, j}) \supseteq F_{\mathrm{full}}^H(F_i)$ remains $100\%$ full-support and the obstructing proper subflat $l'_{i+1}$ is completely annihilated ($A_{l'_{i+1}} \cap F_{i, j} = \emptyset$, $|F_{\mathrm{prop}}^H(F_{i, j})| \le |F_{\mathrm{prop}}^H(F_i)| - 1$).

## Description

Upgrades the greedy core-refinement theorem [[S2888]](1) from 2-adic congruence ($g_{\mathrm{full}}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$) to exact phantom vanishing ($g_{\mathrm{full}}^H \equiv 0$) while lowering the per-step codimension budget from $3s + \lceil\log_2 M\rceil + 1$ to $\psi_*(s) + \lceil\log_2 M\rceil + 1 \le 3(s-1) + \lceil\log_2 M\rceil + 1$. Also shows that branching along any stepping-stone subflat $F_{i+1} = F_i \cap A_{l'_{i+1}}$ preserves $F_{\mathrm{full}}^H(F_i)$ on all outer cosets while annihilating $l'_{i+1}$ on all outer cosets.

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 2.2 (Theorem 2.2).

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Correct. Budget induction checked with skipped $s$ values and overshoot $s_r>\mu_{\max}$; forced Outcome (a) uses $2^{\dim F_r}>M2^{T_*}$, which the hypothesis gives; outer-coset bookkeeping holds. |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: budget induction on S3020, S3021, S2881; no closure step.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 37 Theorem 2.2 uses S3020, S3021, S2881 only; S2622 is not invoked.
- 2026-10-30 attacks/round36-referee/Z2-report.md: route 37 Theorem 2.2 uses S3020, S3021, S2881 only; S2420 not invoked; edge dropped.
- 2026-10-30 attacks/round36-referee/Z4-report.md: uses the phantom-hub clauses of S3021, which stand in S4119; the third display of clause 2 is not used.
- 2026-10-30 Clause 2 uses the split and full-support promotion, which stand in S4160; S2888(1) is only a budget comparison, attacks/round36-referee/Z9-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
