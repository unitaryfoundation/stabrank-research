---
id: S3885
aliases: [S3885]
kind: theorem
title: Proved regimes of subflat slicing on a flat and the overlap containment of its discrepancy locus
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2880, S3881, S3882, S3886, S3797, S4119]
assumes: []
concludes: []
related: [S3025, S3023, S3024, S3883, S3884]
proofs: [attacks/round35-repair/W2-F-note.md#sec-2]
referees: [attacks/round36-referee/referee-N78.md]
superseded_by:
tags: [round35, Dicke, pair-hub, triple-hub, subflat-closure]
lean:
statement_sha: ba9a51404c59081f
---

## Statement

In the setting and notation of [[S3797]] and [[S2880]] ($T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$), let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d > T_*$ with $s_{\mathrm{deep}} := |F_{\mathrm{full}}^{\mathrm{deep}}(F)|$. Suppose one of the following holds:
- (a) $g_{\mathrm{full}, F}^H \equiv 0$ on $F$ and $F_{\mathrm{full}}^H(F) \ne \emptyset$ ([[S3021]]);
- (b) $F$ satisfies the hypotheses of [[S3881]];
- (c) $F$ satisfies the hypotheses of [[S3882]];
- (d) $F = F_v$ satisfies the hypotheses of [[S3886]], with all $\Delta \rho_i \le 2$, or with all $\Delta \rho_i \le 3$ and $d \ge T_* + 3$.

Then
$$|F \cap \Lambda_k| \le |L(F)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k)$$
and
$$\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \subseteq \big(F \cap \operatorname{Ov}_{s_{\mathrm{deep}} + 3}(H_{\mathrm{deep}})\big) \setminus U_{\le T_*}(F).$$

## Description

The proved core of the hub-regular inequality of S3025. S3025 defines hub-regular through "$d$ satisfies S3023(2) or S3024(2)", which admits the unproved regime S3023(2b); regimes (a)-(d) here are exactly what has a proof. For $F = A_{12}$ with $l_1 \ne l_2$ deep, $s_{\mathrm{deep}} \ge 2$ and the locus lies in $\operatorname{Ov}_5(H_{\mathrm{deep}})$; for $F = A_{123}$, in $\operatorname{Ov}_6(H_{\mathrm{deep}})$.

This card supplies the hypothesis of S3883, S3887, S3891-S3894. It does not restate the cell-elimination sentences of S3025(1), (2) or the dichotomy S3025(3). A chain as in S3024 with all bad loci empty is a case of (d): its blocks are congruent on their flats by S3024(1).

Proof: (a) is the first display of S3021(2), (b), (c) are S3881, S3882, (d) is S3886. A point of the locus lies in $\ge 3$ pieces of the proper sector and in the whole full sector, which is disjoint from it.

## Evidence

- `attacks/round35-repair/W2-F-note.md`, section 2.

## History

- 2026-10-30 created in round 35 by agent W2-F, so that S3026, S3027, S3029 do not depend on S3023(2b).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation only.
- 2026-10-30 attacks/round36-referee/Z4-report.md: regime (a) is the first display of S3021(2), which stands as the first display of S4119(2).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N78.md`): Correct. (a)-(d) are S4119(2), S3881, S3882, S3886 verbatim; containment holds on every flat: full and proper deep sectors are disjoint, and full pieces contain $F$. |
- 2026-10-31 Per attacks/round36-referee/referee-N78.md, S0001 is listed and never invoked.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
