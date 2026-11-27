---
id: S36595
aliases: [S36595]
kind: theorem
title: reduction - Q-SK (survival plus per-map Kraft forces m^(1+eps) members) implies gamma(m,m) >= m^(1+eps), hence chi(D^n_2) >= n^(1+eps/2) for large n (S1125)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0030, S0320, S35900]
assumes: [S36633]
concludes: [S1125]
related: [S36590, S36592, S35907]
proofs: [attacks/round55-beyond-linear/04-global-count.md]
referees: [attacks/round55-beyond-linear/05-referee-04.md]
superseded_by:
tags: [reduction, second-layer, survival-count, NORM-BASED, round55]
lean:
statement_sha: 5ec8e3622eeeb982
---

## Statement

If [[S36593]] holds with exponent $\epsilon$, then $\gamma(m,m)=\chi(W_m\otimes W_m)\ge m^{1+\epsilon}$ for all large $m$, and $\chi(D^n_2)\ge n^{1+\epsilon/2}$ for all large $n$.

## Description

Every decomposition $T$ of $W_m\otimes W_m$ is admissible in the sense of S36593: (SV) because each map in $\mathcal M(1,3)$ sends stabilizer states to multiples of stabilizer states or $0$ and the survivors decompose $\mathcal L\psi$, whose rank is at least its weighted-W-law value ([[S0030]]); (PMK) by the proof file's Lemma 4 (if the high part of the image decomposition vanishes the low survivors decompose $\mathcal L\psi$, otherwise the Kraft inequality, NORM-BASED via S35900). Then $\chi(D^{2m}_2)\ge\gamma(m,m)$ ([[S0320]]) and slice monotonicity give the Dicke form.

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Section 2, item 2.

## History

- 2026-11-22 created in round 55 by line 04.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): the sealed Statement names [[S36593]] (deprecated), while `assumes` points at [[S36633]]. The live reduction from that hypothesis is [[S36634]]; `assumes` left as found.
