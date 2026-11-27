---
id: S4041
aliases: [S4041]
kind: theorem
title: Subflat slicing with the full-support sector paid at one low flat per rank
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S0100, S2880, S3783, S3797]
assumes: []
concludes: []
related: [S2883, S3798, S3881, S3882, S3885, S4043, S4044, S4045]
proofs: [attacks/round35-repair/W3-B-note.md#sec-1, attacks/round35-repair/referee-X2.md, attacks/round35-repair/W2-A-note.md#sec-11]
referees: [attacks/round36-referee/referee-N15.md]
superseded_by:
tags: [round35, Dicke, subflat-closure, full-support-absorption, ax-mceliece]
lean:
statement_sha: 5b66b43c29d4f9b4
---

## Statement

In the notation of [[S3797]] ($k\ge2$), let $F$ be an affine flat of dimension $d>T_*$ with $g_{\mathrm{full},F}^{\mathrm{deep}}(x)\in\varpi^{-e_{\mathrm{sh}}}R$ for all $x\in F$. Let $V:=\mathrm{span}_{\mathbb Q(i)}\{\tau_l|_F:l\in F_{\mathrm{full}}^{\mathrm{deep}}(F)\}$, $\rho:=\dim V$, $a_{\mathrm{full}}(F):=a_{\max}(V)$ ([[S0100]]), and $\tau_a:=a_N+\lceil\frac k2(e_{\mathrm{sh}}+a+3)\rceil$ for an integer $a\ge0$. Then:

1. $|F\cap\Lambda_k|\le|L(F)|\,D_k(T_*)+\rho\,D_k\big(\tau_{a_{\mathrm{full}}(F)}-1\big)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k)$.
2. If $a_{\mathrm{full}}(F)\le2$, then
$$|F\cap\Lambda_k|\le\big(|L(F)|+\rho\big)D_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k),\qquad |L(F)|+\rho\le M.$$

## Description

The unconditional replacement for S2883(2), from `attacks/round35-repair/referee-X2.md`, section "Repair of the slicing inequality".

What was wrong with S2883(2): it has only $|L(F)|D_k(T_*)$ on the right, for any $a_{\mathrm{full}}(F)$. The all-character decomposition at $n=12$, $k=2$ (X2, Example E) meets its hypotheses with $a_{\mathrm{full}}=0$, $L(F)=\emptyset$, and the display reads $66\le0$. The depth bound $e_{\mathrm{sh}}+a_{\max}$ is true only on rays of $\Sigma(V)$, and those may be subflats, down to points.

What changes: the rays are paid for. Clause (2) has the cost $\rho D_k(T_*)$, so bounds on $M$ survive and bounds on $|L(F)|$ alone do not. E, E', E'' of X2 all obey it.

Proof, in the note: Nakayama over the DVR $R$ gives an $R$-basis of $\rho$ rays of $L_S(V)$, with coefficients of valuation $\ge-(e_{\mathrm{sh}}+a)$. Rays of dimension $\ge\tau_a$ pass S3783 at $a=a_N$. The others go in the exceptional set, each at cost $\le D_k(\tau_a-1)$.

Clause (2) needs no expansion hypothesis, unlike S3798. The cost-free forms are S3881, S3882, S3885. Clause (2) has no hypothesis on $\rho$, unlike those.

## Evidence

- `attacks/round35-repair/W3-B-note.md`, section 1.
- `attacks/round35-repair/referee-X2.md`, sections "Counterexample checks" and "Repair of the slicing inequality".

## History

- 2026-10-30 created in round 35 by agent W3-B, from the repair in `attacks/round35-repair/referee-X2.md`. New; not refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N15.md`): Correct. Nakayama basis, $I_{\mathrm{hi}}/I_{\mathrm{lo}}$ split, S3783 at $a=a_N$, all margins $\ge3$. The S2880 transfer to $F$ re-derived pointwise. $L(F)$ and the full sector are disjoint, so $\lvert L(F)\rvert+\rho\le M$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
