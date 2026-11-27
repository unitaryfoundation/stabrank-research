---
id: S38191
aliases: [S38191]
kind: theorem
title: TG' implies the goal S0023 (TG implies TG' in the Description) - capped constant-factor growth of the W tower up to height 3 log2 m / log2(1+delta) gives chi(W_m^(x)J) >= m^(2+eps) at J = O(log m), then the height lemma
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S38018]
assumes: [S38190]
concludes: [S0023]
related: [S38019, S38020, S38192, S0629, S0302]
proofs: [attacks/round57-layer-three/16-referee-11.md]
referees: []
superseded_by:
tags: [W-state, tower, reduction, layer-induction]
lean:
statement_sha: 2ceb294b3aa11990
---

## Statement

[[S38190]] implies [[S0023]].

## Description

Remark (proved; why TG$'$ is weaker): [[S38019]] implies [[S38190]] with the same $\delta$, $\epsilon$, $m_0$. Proof: at a height $j$ with $\chi(W_m^{\otimes j})<m^{2+\epsilon}$, TG gives $\chi(W_m^{\otimes(j+1)})\ge(1+\delta)\chi(W_m^{\otimes j})$; at a height with $\chi(W_m^{\otimes j})\ge m^{2+\epsilon}$, monotonicity ($\langle e_1|$ on one block maps $W_m^{\otimes(j+1)}$ to $W_m^{\otimes j}$; basis contractions send stabilizer states to stabilizer states or $0$) gives $\chi(W_m^{\otimes(j+1)})\ge m^{2+\epsilon}$. Either way the minimum is attained.

Proof of the Statement. Let $x=\frac{3\log_2m}{\log_2(1+\delta)}$, so $(1+\delta)^x=m^3$, and $J=\lfloor x\rfloor+1$. By induction on $1\le j\le J$, $\chi(W_m^{\otimes j})\ge\min\{(1+\delta)^{j-1}\lceil m/2\rceil,\ m^{2+\epsilon}\}$: the base is [[S0030]]; the step uses TG$'$ at $j\le\lfloor x\rfloor\le x$ and $\min\{(1+\delta)\min\{A,M\},M\}=\min\{(1+\delta)A,M\}$. At $j=J$: $(1+\delta)^{\lfloor x\rfloor}\frac m2\ge(1+\delta)^{x-1}\frac m2=\frac{m^4}{2(1+\delta)}\ge m^3\ge m^{2+\epsilon}$ for $m\ge2(1+\delta)$, as $\epsilon\le1$. So $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ for all large $m$, with $J(m)=O(\log m)\le m^{\epsilon/4}$ for large $m$; the height lemma [[S38018]] with $\eta=\frac\epsilon4<\frac\epsilon2$ gives [[S0023]].

Same proof as [[S38020]]; the point of the card is that the weaker TG$'$ suffices, so a counterexample to TG at a single crossing step does not touch the route.

## Evidence

`attacks/round57-layer-three/16-referee-11.md`, §1.2, §1.3, §3; `attacks/round57-layer-three/11-layer-induction.md`, §1.3.

## History

- 2026-11-23 created in round 57 by the referee of line 11 (file 16).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
