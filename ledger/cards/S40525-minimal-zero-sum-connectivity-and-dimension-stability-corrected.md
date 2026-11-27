---
id: S40525
aliases: [S40525]
kind: proposition
title: minimal zero-sum connectivity and dimension stability (NORM-BASED, corrected) - every minimal L-term zero-sum is delta-connected with MST_delta(Z) <= L H^(0)_L h(L-1) and max dimension spread at most that bound
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36660, S36780, S36820, S37300]
assumes: []
concludes: []
related: [S37382, S37383, S33375, S35820, S40451]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md, attacks/round62-dicke-beyond-32-25/04-referee-02.md]
referees: []
superseded_by:
tags: [Lagrangian-distance, closure, spanning-tree, structure, zero-sum, NORM-BASED]
lean:
statement_sha: 2ff54792cdc8b2df
---

## Statement

Let $(Z,c)$ be a minimal zero-sum of $L=|Z|\ge2$ stabilizer states on $N_q$ qubits (that is, $\sum_{w\in Z}c_ww=0$, all $c_w\ne0$, and no proper nonempty subset $N\subsetneq Z$ satisfies $\sum_{w\in N}c_ww=0$). Put $B(u,\rho)=\{w\in Z:\delta(u,w)\le\rho\}$, $H^{(0)}_L=\lfloor\Lambda(L)+\log_2L\rfloor-3$ ($\Lambda$ of [[S36660]]), and $h(m)=\sum_{i=1}^m\frac1i$.
(a) For every $u\in Z$ and every integer $\rho\ge0$ with $N=B(u,\rho)\subsetneq Z$, some $v\in Z$ satisfies $\rho<\delta(u,v)\le\rho+H^{(0)}_L$ (with no dimension or budget condition).
(b) Every connected component $C$ of the graph $\mathcal G_t$ ($\delta\le t$) on $Z$ with $C\subsetneq Z$ satisfies $|C|\ge\lfloor t/H^{(0)}_L\rfloor+1$; hence $\mathcal G_{(L-1)H^{(0)}_L}$ is connected on $Z$, and $\mathrm{MST}_\delta(Z)\le L\,H^{(0)}_L\,h(L-1)$.
(c) Consequently, for all $u,w\in Z$, $|d_u-d_w|\le\delta(u,w)\le L\,H^{(0)}_L\,h(L-1)$.

## Description

Statement-hygiene tightening of [[S40451]]: defines $B(u,\rho)=\{w\in Z:\delta(u,w)\le\rho\}$ inline and specifies weighted sub-sums $\sum_{w\in N}c_ww=0$ in the definition of minimal zero-sum. Proof is independently verified in `04-referee-02.md` §2.10, including the $L=2$ edge case and the case where $Z$ contains proportional states (differing by global phase) whose weighted sum does not vanish. NORM-BASED through [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.10 (Proposition 1.13); referee verification in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`, Section 2.10.

## History

- 2026-11-25 created in round 62 by referee 04, superseding [[S40451]] (inline definition of $B(u,\rho)$ in $Z$ and weighted sub-sum phrasing).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
