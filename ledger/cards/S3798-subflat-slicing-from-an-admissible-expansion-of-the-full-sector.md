---
id: S3798
aliases: [S3798]
kind: theorem
title: Subflat slicing from an admissible expansion of the full-support sector
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S2880, S3783, S3797]
assumes: []
concludes: []
related: [S2883, S2884, S2887, S2889, S3881, S3882, S3885, S4006, S4041]
proofs: [attacks/round35-repair/W2-A-note.md#sec-11, attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-3]
referees: [attacks/round37-referee/referee-R05.md]
superseded_by:
tags: [round35, Dicke, subflat-closure, full-support-absorption]
lean:
statement_sha: 26f85ae21744db5b
---

## Statement

In the notation of S3797 ($k\ge2$), let $F$ be an affine flat of dimension $d>T_*$ with $g_{\mathrm{full},F}^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in F$. Suppose $g_{\mathrm{full},F}^{\mathrm{deep}}=\sum_ib_i\sigma_i\mathbf 1_{B_i}$ on $F$ with $b_i\in\mathbb Q(i)$, $B_i\subseteq F$ affine flats, $\sigma_i$ Clifford phases, and
$$\Big\lceil\frac{2(\dim B_i-a_N)}k\Big\rceil+v_\varpi(b_i)\ge3\quad\text{for all }i.$$
Then
$$|F\cap\Lambda_k|\le h_{F\cap\Lambda_k}(k)\le|L(F)|\cdot D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k).$$

## Description

Corrected form of S2883(2). What was wrong with S2883(2): its proof writes $g_{\mathrm{full},F}^{\mathrm{deep}}$ as $\sum\hat c_l\tau_l\mathbf 1_F$ with depth $\le e_{\mathrm{sh}}+a_{\mathrm{full}}(F)$, where $a_{\mathrm{full}}=a_{\max}$. But $a_{\max}$ is measured against $L_S(V)$, whose rays may be proper subflats; R12's example has $\rho=4$, $a_{\max}=2$, full-support depth 4. The inequality of S2883(2) is not refuted; its step is false as written. Its threshold is also one below the proof at $k=2$.

Here the expansion is a hypothesis. It holds for a full-support expansion of depth $e_{\mathrm{sh}}+a$ when $d\ge a_N+\lceil\frac k2(e_{\mathrm{sh}}+a+3)\rceil$, for $k\ge2$, or $d\ge a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+a+3)\rceil$, for $k\ge3$. For subflat rays, count their dimension. S3881 and S3882 are instances; S3885 lists the regimes with a proof.

So S2883(2) holds as sealed if $a_{\mathrm{full}}(F)$ is read as full-support depth and $k\ge3$. Clause (1) of S2883 is S3880 in sharper form.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 11.
- `attacks/round31-argon/30-telescoping-coset-hub-elimination.md`, Theorem 3.2(2).
- `attacks/round35-repair/referee-R12.md`, S3023 note and findings.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2883(2).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: the Description's sentence that the inequality of S2883(2) is not refuted is superseded by X2 Example E; the card itself stands.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R05.md`): Minor. The pointer cites S2880 on $F$, beyond its sealed global setting. S2880's steps are pointwise and rerun on $F$; the rest (S3783, S0047) checks. Repair in the note. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
