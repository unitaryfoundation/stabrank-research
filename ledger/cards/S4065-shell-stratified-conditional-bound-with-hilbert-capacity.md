---
id: S4065
aliases: [S4065]
kind: theorem
title: Shell-stratified conditional bound |L| >= delta C(n,k) / D_k(T_*) with the capacity of S0041
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2669, S3906]
assumes: []
concludes: []
related: [S2670, S2671, S4062, S3851]
proofs: [attacks/round35-repair/W3-D-note.md#sec-2]
referees: [attacks/round37-referee/referee-R31.md]
superseded_by:
tags: [Dicke, shell-stratified, conditional-bound, successor]
lean:
statement_sha: eedc624870c6f543
---

## Statement

In the setting of [[S2669]], with $a_2$ read as $a_N=\lceil\log_2\binom nk\rceil$ ([[S3906]]), $T_*=a_N-1+\lceil5k/2\rceil$, $D_k$ as in [[S0041]] and $h$ the Hilbert function of [[S0047]], suppose $h_{\mathcal E_2}(k)\le(1-\delta)\binom nk$ for some $\delta\in(0,1]$. Then $|L|\ge\delta\binom nk/D_k(T_*)$. If moreover $M=\chi(D^n_k)$, then $\chi(D^n_k)\ge\delta\binom nk/D_k(T_*)$, and for fixed $k$ the right side is $\Omega_{k,\delta}\big((n/\log n)^k\big)$.

## Description

Successor of S2670 ($k=3$) and S2671 ($k=5$). Their displays use $D_3(T)=1+3(T-2)$ and $D_5(T)=1+10(T-4)+5\binom{T-3}2$ "by S2140". These are no capacities: a $T$-subcube holds $\binom T3$ points of $\Lambda_3$, and S2140 states no such bound. W2-D found the same fault in S2956. So the sealed rates $n^3/\log n$ and $n^5/\log^2n$ are not proved; their truth is unknown. The capacity of S0041 gives $n^3/\log^3n$ and $n^5/\log^5n$, which is all this proof gives.

Both sealed cards also claim to settle goals through these rates. For $k\ge3$ the corrected rate still beats $n^{2+\epsilon}$, so under the hypothesis at all large $n$ for rank-attaining decompositions, S0622 and S0023 follow. S0351, which asks $\Omega(n^3)$, does not.

## Evidence

`attacks/round35-repair/W3-D-note.md`, section 2.

## History

- 2026-10-30 created in round 35 by agent W3-D as successor of S2670 and S2671.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R31.md`): Correct. S2669(2) at $E_{\mathrm{strat}}=\mathcal E_2$ plus the hypothesis gives $\delta\binom nk\le\lvert L\rvert D_k(T_*)$; the rate follows from S3906 at $e=2$ and $\binom nk\ge(n/k)^k$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
