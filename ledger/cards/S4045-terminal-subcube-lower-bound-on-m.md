---
id: S4045
aliases: [S4045]
kind: theorem
title: Coordinate subcube with congruent full sector of depth at most 2 forces M >= delta C(n_Q, k) / D_k(T*)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S3797, S4041, S4090]
assumes: []
concludes: []
related: [S2886, S2890, S3225, S3744, S4046]
proofs: [attacks/round35-repair/W3-B-note.md#sec-3]
referees: [attacks/round36-referee/referee-N94.md]
superseded_by:
tags: [round35, Dicke, coordinate-subcube, fixed-k, superquadratic-reduction]
lean:
statement_sha: fc94b4057861d40f
---

## Statement

In the notation of [[S3797]], let $\mathcal Q=\mathbb F_2^S\times\{0\}$ be a coordinate subcube with $n_{\mathcal Q}:=|S|>T_*$ satisfying the hypotheses of [[S4041]](2), with $\rho$ as there, and suppose $h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal Q))}(k)\le(1-\delta)\binom{n_{\mathcal Q}}k$ for some $\delta\in(0,1]$. Then
$$M\ge|L(\mathcal Q)|+\rho\ge\frac{\delta\binom{n_{\mathcal Q}}k}{D_k(T_*)}.$$
In particular, if $k\in\{3,5,7\}$, $e_{\mathrm{sh}}=0$, $M=\chi(D^n_k)$ and $n_{\mathcal Q}\ge n^{(2+\epsilon_0)/k}$ with $\epsilon_0>0$, then $\chi(D^n_k)=\Omega_{k,\delta}\big(n^{2+\epsilon_0}/(\log n)^k\big)$.

## Description

What survives of S2886(3a) and of the cascade clause S2890(3). S2886(3a), with $|L(\mathcal Q_R)|$ alone and the term $+\sum r_i$, is false (`attacks/round35-repair/referee-X2.md`, Example E'); so is the weaker $M\ge\dots+\sum r_i$ (the $n=301$ variant there). The term is dropped. It never affected the rate.

No cascade is needed: the proof uses only the subcube. By S0623, if the hypothesis holds for all large $n$ with fixed $\epsilon_0$, then $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ for every $\epsilon'<\epsilon_0$. The hypothesis is open, and without $a_{\mathrm{full}}(\mathcal Q)\le2$ the bound on $M$ is unproved. That is the missing step of S2890(3).

Proof: $|\mathcal Q\cap\Lambda_k|=\binom{n_{\mathcal Q}}k$. Insert the hypothesis in S4041(2). For the rate, $\binom{n_{\mathcal Q}}k\ge(n_{\mathcal Q}/k)^k$ and $D_k(T_*)=O_k((\log n)^k)$ by S2420's definition, as $T_*=O_k(\log n)$.

## Evidence

- `attacks/round35-repair/W3-B-note.md`, section 3.
- `attacks/round35-repair/referee-X2.md`, sections on S2886 and "Repair of the slicing inequality".

## History

- 2026-10-30 created in round 35 by agent W3-B, from the repair in `attacks/round35-repair/referee-X2.md`, successor of S2886(3a), for S2890(3) and S3225 Route D.
- 2026-10-30 attacks/round36-referee/Z2-report.md: S2420 gives only the definition of $D_k$; the description's citation means S4090, same definition.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N94.md`): Correct. $|\mathcal Q\cap\Lambda_k|=\binom{n_{\mathcal Q}}k$, S4041(2) plus the hypothesis give both inequalities; rate needs only $n_{\mathcal Q}>T_*\ge k$ and $T_*=O_k(\log n)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
