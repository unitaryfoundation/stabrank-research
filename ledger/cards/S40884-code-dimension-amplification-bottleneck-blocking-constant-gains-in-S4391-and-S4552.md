---
id: S40884
aliases: [S40884]
kind: proposition
title: Code-dimension amplification D^(2d - 1) blocks constant improvements in S4391 and S4552 from multi-cluster elimination
status: refereed
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S2300, S2301, S4391, S4552, S40760, S40883]
assumes: []
concludes: []
related: [S39565, S40881]
proofs: [attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md]
referees: [attacks/round62-dicke-beyond-32-25/16-referee-13.md]
superseded_by:
tags: [barrier, block-elimination, multi-cluster, exponent-constant, T-state, NORM-BASED, round62]
lean:
statement_sha: a437aab8b05c02df
---

## Statement

1. *(Universal rank-extent DP [[S4391]]):* When eliminating $m=2d-1$ clusters of size $r$ in stabilizer codes $\mathcal C_1,\dots,\mathcal C_m$ of dimensions $D_i\le D=(2t)^{\alpha_0r}$ ($\alpha_0=4$ in [[S2300]](3)/[[S4391]]) via [[S40760]] ($d=2$) or [[S40883]] (general $d\ge1$), the enlarged code dimensions $\widetilde D_j$ satisfy the sharp worst-case scaling $\widetilde D_j\ge\prod_{i=1}^mD_i\approx D^{2d-1}$ (additive exponent $\alpha_d=(2d-1)\alpha_0$). Plugging $\alpha_d=(2d-1)\alpha_0$ and branching factor $\gamma_d=2^d$ per $(2d-1)r$ removed terms into the adaptive-threshold DP optimization of [[S4391]] gives exponent constant
   $$C_{\mathrm{DP}}(d)=\sqrt{\frac{2\alpha_d\log_2\gamma_d}{2d-1}}=\sqrt{2d\alpha_0}=\sqrt d\,C_{\mathrm{DP}}(1)=2\sqrt{2d},$$
   strictly worse than [[S4391]]'s $d=1$ constant $2\sqrt2$ for every $d\ge2$.
2. *(Chain theorem [[S4552]] for $T^{\otimes n}$):* In [[S4552]], keeping $\log_2\widetilde D_j\le(J-j)/\beta$ under $\log_2\widetilde D_j\approx(2d-1)\kappa_j$ shrinks the per-cluster budget to $\kappa_j\le\frac{J-j}{(2d-1)\beta}$; removing $m=2d-1$ clusters of size $\kappa_j/(4L)$ eliminates total size $(J-j)/(4\beta L)$ (unchanged from $d=1$) while paying $d$ bits of mass (vs $1$ bit at $d=1$), worsening the leading constant of [[S4552]] from $\beta/8$ to $\beta/(8d)$.
3. *(Pairwise-intersection obstruction at $D_j=1$):* Even for $D_1=D_2=D_3=1$, three stabilizer states on $n=2m$ qubits that do not trigger [[S2300]] code merging can satisfy $a_{12}+a_{13}+a_{23}=\frac32n>n$ (e.g. $|0^m\rangle|+^m\rangle$, $|1^m\rangle|0^m\rangle$, $|0^m\rangle|+i\rangle^{\otimes m}$, with pairwise overlaps $\in\{0,2^{-m/2}\}$ and $a_{12}=a_{13}=a_{23}=m$), making the rank lower bound of [[S40760]](1) non-positive.

## Description

NORM-BASED. Quantifies why the multi-cluster breakthroughs [[S40760]] ($4^{1/3}$) and [[S40883]] ($2^{d/(2d-1)}\searrow\sqrt2$) do not immediately improve the universal asymptotic constants in [[S4391]] ($\log_2\mathcal S_{\mathrm{DP}}(t)\le2\sqrt2\sqrt{tL_t}$), [[S2303]] ($Q(n)$), or [[S4552]] ($\chi_\delta(T^{\otimes n})$). The gain in branching rate $2^{d/(2d-1)}<2$ applies only at $D=O(1)$ (general-position single-state elimination); for large clusters of dimension $D>1$, intersecting $2d-1$ groups $H_j$ of codimension $\log_2D$ inflates $\widetilde D_j$ to $D^{2d-1}$, which cancels the $1/(2d-1)$ divisor and leaves an extra factor $\sqrt d$ (in [[S4391]]) or $d$ (in [[S4552]]).

## Evidence

- `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md`, Section 1.5 (Proposition 5).

## History

- 2026-11-25 created in round 62 by line 13.
