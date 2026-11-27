---
id: S3881
aliases: [S3881]
kind: theorem
title: Subflat slicing inequality for full-support rank at most 3 on a core-regular flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0047, S0100, S2342, S2880, S3797, S4170, S4220]
assumes: []
concludes: []
related: [S3023, S3024, S3885, S0421, S0425]
proofs: [attacks/round35-repair/W2-F-note.md#sec-1, attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md#sec-3]
referees: [attacks/round36-referee/referee-N31.md]
superseded_by:
tags: [round35, Dicke, subflat-closure, full-support-absorption, ax-mceliece]
lean:
statement_sha: bc154b82d04ad9e4
---

## Statement

In the setting and notation of [[S3797]] and [[S2880]] ($n \ge k \ge 2$, $\varpi^3$-normalized coefficients, $e_{\mathrm{sh}} \ge 0$, $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$), let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d > T_*$ with $F_{\mathrm{full}}^{\mathrm{deep}}(F) \ne \emptyset$ and $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F$, and let $\rho := \dim_{\mathbb{Q}(i)} \operatorname{span}\{\tau_l|_F : l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)\}$. Then
$$|F \cap \Lambda_k| \le h_{F \cap \Lambda_k}(k) \le |L(F)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k) \le |L(F)| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \setminus U_{\le T_*}(F)}(k)$$
whenever one of the following holds: (i) $\rho \le 2$; (ii) $\rho = 3$ and $d \ge T_* + 3$; (iii) $\rho = 3$, $k \ge 3$ and $d \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 6)\rceil$.

## Description

Successor of clause (2a) of S3023, split from the faulty (2b). The only change is that the unsplit branch (iii) now says $k \ge 3$: its threshold is one below the proof of S0052, and integrality of valuations rescues it only for $k \ge 3$ (R12). Branches (i), (ii) hold at $k = 2$ too.

Proof: on $F$ the proper deep sum is pair-exchanged by S2880, and $g_{\mathrm{full}, F}^{\mathrm{deep}}$ is expanded in stabilizer rays. For $\rho \le 2$ two ratio values give full-support depth $\le e_{\mathrm{sh}} + 2$. For $\rho = 3$, S0183 gives depth $\le e_{\mathrm{sh}} + 2$ on rays of codimension $\le 2$, or a Smith-form count gives full-support depth $\le e_{\mathrm{sh}} + 3$. Then the Gauss-sum closure of S0052 on $F$ finishes; see the note, Lemma 1.1.

This card rests only on the definitions and clause (1) of S2883, not on the replacement step of S2883(2), which R12 reports false as written.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 1.
- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 3.1(2a).
- `attacks/round35-repair/referee-R12.md`, S3023 note.

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3023(2a).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation only; the congruence is a hypothesis, so clause (1) of S2883 is not needed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N31.md`): Minor. Lemma 1.1, all four expansions and the $k\ge3$ boundary check. "S2880 on $F$" is not the sealed theorem but a rerun; I reran it from the congruence off $U_{\le T_*}(F)$. |
- 2026-10-30 $k\ge2$: its closure on $F$ needs only S4170(1) (N31); attacks/round36-referee/Y1-report.md.
- 2026-10-31 Edge S0183 re-pointed to S4220: the $\rho=3$ expansion needs depth at most 2 on rays of codimension at most 2, its last clause; see attacks/round36-referee/Y6-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
