---
id: S38020
aliases: [S38020]
kind: theorem
title: TG implies the goal S0023 - constant-factor growth of the W tower up to height 3 log2 m / log2(1+delta) gives chi(W_m^(x)J) >= m^(2+eps) at J = O(log m), then the height lemma
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0030, S38018]
assumes: [S38019]
concludes: [S0023]
related: [S0629, S38010, S0622]
proofs: [attacks/round57-layer-three/11-layer-induction.md]
referees: [attacks/round57-layer-three/16-referee-11.md]
superseded_by:
tags: [W-state, tower, reduction, layer-induction]
lean:
statement_sha: 3704a02144c91123
---

## Statement

[[S38019]] implies [[S0023]].

## Description

Proof. Let $\delta,\epsilon,m_0$ be as in [[S38019]], $x=\frac{3\log_2m}{\log_2(1+\delta)}$ and $J(m)=\lfloor x\rfloor+1$. Monotonicity: $\chi(W_m^{\otimes(j+1)})\ge\chi(W_m^{\otimes j})$ (contract one block with $\langle e_1|$; contraction by a basis bra sends stabilizer states to stabilizer states or $0$). If some $j<J$ has $\chi(W_m^{\otimes j})\ge m^{2+\epsilon}$, then $\chi(W_m^{\otimes J})\ge m^{2+\epsilon}$. Otherwise S38019 applies at $j=1,\dots,J-1$ (all $\le x$), and with $\chi(W_m)=\lceil m/2\rceil$ ([[S0030]]) $\chi(W_m^{\otimes J})\ge(1+\delta)^{\lfloor x\rfloor}\frac m2\ge(1+\delta)^{x-1}\frac m2=\frac{m^4}{2(1+\delta)}\ge m^{2+\epsilon}$ for $m\ge2(1+\delta)$, as $\epsilon\le1$. So $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ for all large $m$, with $J(m)=O(\log m)\le m^\eta$ for every fixed $\eta>0$ and large $m$. The height lemma [[S38018]] with any $\eta<\frac\epsilon2$ gives [[S0023]].

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.3.

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/16-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
