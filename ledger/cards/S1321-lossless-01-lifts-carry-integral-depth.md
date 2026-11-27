---
id: S1321
aliases: [S1321]
kind: theorem
title: lossless 0/1 lifts - A_01(M) >= e_min(c) for every integral c with a lossless 0/1 lift; unit-scalar lifts keep the whole valuation profile
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0164, S0585, S1320]
assumes: []
concludes: []
related: [S0925, S0627, S0426, S0381, S0663, S0380, S0921, S1060, S1220, S1322, S0169, S1327, S1329]
proofs: [attacks/round29-depth/36-unit-tower-growth.md]
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [exchange, 0/1-target, contraction, rank-attaining, round29]
lean:
statement_sha: c2e4c69e2d5908da
---

## Statement

Call a vector $\tilde t\in\{0,1\}^{2^{n+k}}$ a lossless $0/1$ lift of $c\in\mathbb Z[i]^{2^n}$ if $\Phi\tilde t=c$ for the contraction $\Phi$ with some unnormalised stabilizer state $\varphi$ on $k$ qubits ([[S1320]]) and $\chi(\tilde t)=\chi(c)$. (1) If $c$ has a lossless $0/1$ lift $\tilde t$, then $e^{\min}(\tilde V,\tilde t)\ge e^{\min}(c)$ for every rank-attaining span $\tilde V$ of $\tilde t$; hence $A_{01}(M)\ge\sup\{e^{\min}(c):c\ \text{integral},\ \chi(c)=M,\ c\ \text{has a lossless}\ 0/1\ \text{lift}\}$ ([[S0585]]). (2) If $c=\sum_{l\le M}\beta_ls_l$ with $\chi(c)=M$, and $\tilde s_l$ are stabilizer states with $\Phi\tilde s_l=s_l$ such that $\tilde t=\sum_l\beta_l\tilde s_l$ is $0/1$, then $\tilde t$ is a lossless $0/1$ lift of $c$ and $\tilde t=\sum_l\beta_l\tilde s_l$ is a rank-attaining decomposition with the same coefficient vector, hence the same valuation classes $J_j,W_j$ and depth ([[S0164]]).

## Description

Unit values can be traded for qubits. Call the lifts of (2) (all $\sigma_l=1$) *unit-scalar lifts*; the graph lifts of [[S1327]] are a special case, and for one ancilla with $\varphi=(1,\varphi_1)$ the two notions coincide ([[S1329]] cases (1), (2)), but not in general ($\varphi=\delta_0$, $\tilde s=s\otimes(1,1)$). Any statement about the valuation profile of rank-attaining decompositions that holds for all $0/1$ targets (a class-growth law, a depth law per decomposition) holds verbatim for every rank-attaining decomposition of an integral vector that admits a lift as in (2); "depth" there is the basis depth $e(B,\cdot)$ of [[S0100]], and the carries are not equal but satisfy $\Phi\tilde c_j=c_j$. Moreover (referee, route 46): if $\{s_l\}$ is lattice-maximal in $V$ then $\{\tilde s_l\}$ is lattice-maximal in $\tilde V$ (since $\Phi(L_S(\tilde V))\subseteq L_S(V)=L_B$ and $\Phi^{-1}(L_B)\cap\tilde V=L_{\tilde B}$), so $e^{\min}(\tilde V,\tilde t)=e^{\min}(V,c)$ and the tower normal form [[S0169]] transfers. And if the integral vector of [[S0381]] on a two-strand chain span with $L$ levels ([[S0663]]: unique rank-attaining span, $e^{\min}=(M+2)/2$, $M=4L+2$) had a lossless $0/1$ lift, then $A_{01}(M)\ge(M+2)/2$ at that $M$. For one $L\ge3$ this breaks the $2\log_2M$ law for $0/1$ targets; lifts for infinitely many $L$ would refute [[S0925]] and [[S0627]]. So the $0/1$ hypothesis of [[S0925]] can act only through the rank of $0/1$ lifts, as in the chain rank counts [[S0921]], [[S1060]], [[S1220]]. Proof: (1) is [[S1320]](3); (2): $\chi(\tilde t)\le M$ by construction and $\ge\chi(c)=M$ by [[S1320]](3).

## Evidence

- `attacks/round29-depth/36-unit-tower-growth.md` Corollaries 2.5 and 2.6, Section 6.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed Correct after fixes by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 2): (1) and (2) re-derived; title "graph lifts" changed to "unit-scalar lifts" (the route's Cor 2.6 term clashes with S1327); Description: "for every $L$ it would refute" changed to "lifts for infinitely many $L$ would refute", lattice-maximality transfer added. Statement unchanged. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
