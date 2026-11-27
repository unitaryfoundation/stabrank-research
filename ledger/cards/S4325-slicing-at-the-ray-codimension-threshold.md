---
id: S4325
aliases: [S4325]
kind: theorem
title: Slicing on a flat at the a_max threshold raised by the ray codimension bound, every rank
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S2620, S3783, S3797, S4041, S0047, S2880]
assumes: []
concludes: []
related: [S3025, S3881, S3882, S3885, S4322]
proofs: [attacks/round38-prove/P01-note.md#S4325]
referees: [attacks/round38-prove/referee-Q02.md]
superseded_by:
tags: [Dicke, subflat-closure, full-support-absorption, round38]
lean:
statement_sha: 014af66383a99c46
---

## Statement

In the notation of [[S3797]], [[S4041]] ($k\ge2$), let $F$ be an affine flat of dimension $d>T_*$ with $F_{\mathrm{full}}^{\mathrm{deep}}(F)\ne\emptyset$ and $g_{\mathrm{full},F}^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in F$. Let $V$, $\rho$, $a_{\mathrm{full}}(F)=a_{\max}(V)$ and $\tau_a=a_N+\lceil\frac k2(e_{\mathrm{sh}}+a+3)\rceil$ be as in [[S4041]], let $r$ be the relative linear-part rank of the family on $F$ ([[S2620]]), and put $A=2(\rho-1)+r$. If $d\ge A+\tau_{a_{\mathrm{full}}(F)}$, then
$$|F\cap\Lambda_k|\le|L(F)|\,D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k).$$

## Description

The repair R12 suggests for S3023(2b): add the ray codimension to the threshold. That step of S3023(2b) failed because $a_{\max}$ measures rays that may be proper subflats. S2620(3) bounds their codimension by $A$. With that bound, every ray of the expansion in the proof of S4041 has dimension $\ge\tau_a$, so the set $I_{\mathrm{lo}}$ of that proof is empty and the cost term of S4041(1) vanishes.

There is no bound on $\rho$ and no use of S2902, S2904. It does not prove S3023(2b): the threshold is higher by $A+1$.

## Evidence

`attacks/round38-prove/P01-note.md`, section S4325. `attacks/round35-repair/W3-B-note.md`, section 1. `attacks/round35-repair/referee-R12.md`, S3023.

## History

- 2026-10-31 created in round 38 by agent P01.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q02.md`): Correct. S2620(3) on each ray gives $\dim B_i\ge d-A\ge\tau_a$, so $I_{\mathrm{lo}}=\emptyset$ in the S4041(1) proof; S3783 at $a=a_N$ passes every piece, and the $\rho$ cost term disappears. All ranges check. |
- 2026-10-31 attacks/round38-prove/P01-report.md: R12's repair of S3023(2b), threshold raised by the ray codimension bound, every rank.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
