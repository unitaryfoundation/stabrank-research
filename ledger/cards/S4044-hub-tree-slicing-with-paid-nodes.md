---
id: S4044
aliases: [S4044]
kind: theorem
title: Additive outer-branch-free bound over a tree of flats whose nodes pay M at cost D_k(T*)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S2880, S3797, S3883]
assumes: []
concludes: []
related: [S2889, S2890, S3225, S3891, S4041]
proofs: [attacks/round35-repair/W3-B-note.md#sec-2]
referees: [attacks/round36-referee/referee-N94.md]
superseded_by:
tags: [round35, Dicke, recursive-hub-tree, additive-hub-bound, outside-layer]
lean:
statement_sha: 5d2db81341fb08ad
---

## Statement

Let $\mathcal H$, $\mathcal V$, $B_{\mathrm{tot}}$, $F_u$, $\Delta_3(F_u)$, $\Delta_{3,\mathrm{rem}}^{\mathrm{in}}(F_u)$, $\Delta_3^{\mathrm{out}}(F_u)$ be as in [[S3883]], without its slicing hypothesis. If every non-root $u$ satisfies $|F_u\cap\Lambda_k|\le M\,D_k(T_*)+h_{\Delta_3(F_u)}(k)$, then
$$\binom nk\le(B_{\mathrm{tot}}+1)\,M\,D_k(T_*)+\sum_{u\in\mathcal V}\Big(\big|\Delta_{3,\mathrm{rem}}^{\mathrm{in}}(F_u)\big|+h_{\Delta_3^{\mathrm{out}}(F_u)}(k)\Big).$$

## Description

What survives of the end of S2889(2), the form with $(B+1)M$. The first display of S2889(2), with $\sum|L(A_*^{(b)})|$, is false (`attacks/round35-repair/referee-X2.md`, Example E with $B=1$). A star with $B$ leaves gives the S2889(2) form.

The hypothesis on a node holds under S4041(2) and in every regime of S3885. So S3883's last bound, and S3891's rank bound, hold under this weaker node hypothesis, with the same proof.

Whether a node with $a_{\mathrm{full}}(F_u)\ge3$ and no regime of S3885 obeys the hypothesis is open. That is the missing step of S2890(2).

Proof: the induction of S3883 from the leaves up, with the node cost $|L(F_u)|$ replaced by $M$. See the note.

## Evidence

- `attacks/round35-repair/W3-B-note.md`, section 2.
- `attacks/round35-repair/W2-F-note.md`, section 2, for the induction.
- `attacks/round35-repair/referee-X2.md`, section "Repair of the slicing inequality".

## History

- 2026-10-30 created in round 35 by agent W3-B, from the repair in `attacks/round35-repair/referee-X2.md`, for S2890(2) and S3225 Route C.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N94.md`): Correct. $(*)$ checked; induction from the leaves gives $|F_u\cap\Lambda_k|\le W(u)$; S2880(3) at the root with $|L|\le M$ gives $W(\mathrm{root})$, and $|\mathcal V|=B_{\mathrm{tot}}+1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
