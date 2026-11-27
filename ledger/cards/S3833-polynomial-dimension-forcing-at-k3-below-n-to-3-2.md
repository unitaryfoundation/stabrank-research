---
id: S3833
aliases: [S3833]
kind: proposition
title: Below n^(3/2 - eps) pieces at k = 3, every cover of the two-scale 3-overlap has Hilbert function at least 3/4 C(n,3)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3832]
assumes: []
concludes: []
related: [S2707, S0351]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
referees: [attacks/round37-referee/referee-R28.md]
superseded_by:
tags: [Dicke, third-layer, two-scale-slicing, successor]
lean:
statement_sha: 92e761580a5c317d
---

## Statement

In the setting of [[S3832]] at $k=3$, let $0<\epsilon<\frac12$, $M\le n^{3/2-\epsilon}$, $T_1=\lfloor\frac12n^{1/2+\epsilon/3}\rfloor$ and $T_2=\lfloor\frac12n^{2\epsilon/3}\rfloor$. Then for all $n\ge n_0(\epsilon)$ we have $T_2\ge T_*$,
$$|L_{T_1}|\,D_3(T_1)+\binom{|H^{>T_1}_{\mathrm{deep}}|}2D_3(T_2)\ \le\ \frac14\binom n3,$$
and hence $h_{E_{\mathrm{ov}}}(3)\ge\frac34\binom n3$ for every cover $E_{\mathrm{ov}}$ as in [[S3832]].

## Description

The specialization in clause 1 of the deprecated [[S2707]]. Numerics of route 21 Theorem 5.2: $M\,D_3(T_1)\le(\frac1{48}+o(1))n^3\le\frac17\binom n3$ and $\binom M2D_3(T_2)\le(\frac1{96}+o(1))n^3\le\frac1{14}\binom n3$. $T_*=O(\log n)$ here, so $T_2\ge T_*$ for large $n$.

The root's closing sentence is immediate from the definitions: a point $x\in\mathrm{Ov}_3(H^{>T_1}_{\mathrm{deep}})\setminus U^{\mathrm{pair}}_{T_1,T_2}$ has $\dim A_l>T_1$ for each active $l\in H^{>T_1}_{\mathrm{deep}}$, and $\dim(A_{l_1}\cap A_{l_2})>T_2$ for each active pair. It is not repeated in the Statement.

## Evidence

Route 21, Theorem 5.2 and proof (1), rechecked. `attacks/round35-repair/referee-R05.md` confirms the numerics.

## History

- 2026-10-30 created in round 35 by agent W2-C as successor of S2707, clause 1.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R28.md`): Correct. Sum is $(\frac1{32}+o(1))n^3$ against $\frac14\binom n3\sim\frac{n^3}{24}$; $T_1\ge T_2\ge T_*=O(\log n)$ for large $n$; S3832 gives the Hilbert bound. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
