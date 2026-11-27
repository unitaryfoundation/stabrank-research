---
id: S4013
aliases: [S4013]
kind: theorem
title: Forced low-codimension cut rank on a flat of a cell under a small layer section
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3805, S3806, S4010, S4015]
assumes: []
concludes: []
related: [S3200, S3201, S3205, S2782]
proofs: [attacks/round35-repair/W2-L-note.md#s4013]
referees: [attacks/round37-referee/referee-R13.md]
superseded_by:
tags: [round35, cut-rank, point-anchored-slice, kraft]
lean:
statement_sha: 0587c60d21799827
---

## Statement

In the setting of [[S4010]], let $T\subseteq H$, $x_0\in\Omega_T^\circ$, let $E$ be an affine flat with $x_0\in E\subseteq A_T$, and let $k_0\ge0$ be an integer and $b\ge0$ real. Put $\mathcal A:=\{l\in H\setminus T:E\cap A_l\ne\emptyset\}$, $c_*:=\lceil b\rceil+k_0+\lceil\log_2(2|\mathcal A|+1)\rceil+1$, and $S_{\mathrm{low}}:=\{l\in\mathcal A:\mathrm{codim}_E(E\cap A_l)\le c_*\}$. For each $l\in S_{\mathrm{low}}$ choose an affine functional $\alpha_l:E\to\mathbb F_2$ with $\alpha_l|_{E\cap A_l}\equiv0$ and $\alpha_l(x_0)=1$, and put $F_E:=\{x\in E:\alpha_l(x)=1\ \forall l\in S_{\mathrm{low}}\}$. Suppose
$$\dim E\ge T_*+\lceil b\rceil+k_0+\lceil\log_2(2|L|+1)\rceil+2,$$
and that every affine flat $F$ with $x_0\in F\subseteq E$ and $\mathrm{codim}_E(F)\le k_0$ has $b$ as a cell exponent of $T$ and satisfies $|F\cap\Lambda_k|<2^{\dim F-b-1}$. Then $\mathrm{codim}_E(F_E)\ge k_0+1$; in particular $|S_{\mathrm{low}}|\ge k_0+1$.

## Description

Unified form of route 46 Theorem 1.1(4) and of the last bullet of Theorem 2.1(2). The hypothesis on layer sections holds in two cases: (a) $E$ singleton-pinned and $\dim E\ge k_0+\lfloor b\rfloor+2$ (Thm 1.1(4)); (b) $E\subseteq F_*(T)$ and $\dim E\ge k_0+d^+(b,k-r_1(T))$ (Thm 2.1(2)). Route 46 Theorem 6.1(2)(c) applies case (b) at $b=6$ on a deep 4-cell but omits the condition $d_*(T)\ge k_0+d^+$; with it restored, (c) is this card with S4021. Without it the statement is not proved, since the $D_{k-r_1}$ loss in S4015 is then uncontrolled.

The proof does not need S2483(3) (Overclaimed, `attacks/round35-repair/referee-R03.md`), only S3805 and S3806.

## Evidence

`attacks/round35-repair/W2-L-note.md`, section S4013.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3200, S3201 and S3205 for this clause.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R13.md`): Correct. Union bound on $F_E$ with the two tails each at most $2^{-\lceil b\rceil-3}$ contradicts the lower bound $2^{-b-1}$; S3805 gives $\mathrm{codim}_E(F_E)\le\lvert S_{\mathrm{low}}\rvert$. All constants re-derived. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
