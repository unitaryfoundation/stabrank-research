---
id: S38019
aliases: [S38019]
kind: conjecture
title: Conj TG - tower growth - for some delta > 0, chi(W_m^(x)(j+1)) >= (1+delta) chi(W_m^(x)j) for all j <= 3 log2 m / log2(1+delta) with chi(W_m^(x)j) < m^(2+eps)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38018, S38020, S38010, S37700, S33303, S0629, S0023]
proofs: []
referees: []
superseded_by:
tags: [W-state, tower, product, layer-induction, open]
lean:
statement_sha: 7718df85bf6c43d1
---

## Statement

There are $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for every integer $m\ge m_0$ and every integer $j$ with $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ and $\chi(W_m^{\otimes j})<m^{2+\epsilon}$ one has $\chi(W_m^{\otimes(j+1)})\ge(1+\delta)\,\chi(W_m^{\otimes j})$.

## Description

The user's layer induction in multiplicative form with the weakest per-layer gain: a constant factor, needed only for logarithmically many layers and only below rank $m^{2+\epsilon}$. It implies the goal [[S0023]] ([[S38020]] via the height lemma [[S38018]]); it does not give a fixed layer ([[S0622]]). Any $\delta>0$ is enough.

What is known: [[S37700]] gives $\chi(W_m\otimes\Phi)\ge(m^2\chi(\Phi))^{2/5}2^{-O(\sqrt{\log m})}$, which is $\ge(1+\delta)\chi(\Phi)$ whenever $\chi(\Phi)\le m^{4/3}2^{-C\sqrt{\log m}}$; so TG is open exactly in the window $m^{4/3-o(1)}\le\chi(W_m^{\otimes j})<m^{2+\epsilon}$. Through the descent [[S37941]] it needs a per-stage drop $\ge4\delta\chi(W_m^{\otimes j})/m$: below the block size $m$ up to rank $m^2/(4\delta)$, above it in the last stretch, so sharing ($\gg m$ terms per move) is still needed at the top of the tower.

Restatement check. (1) It holds if product decompositions are optimal on the tower (gain $\lceil m/2\rceil$). (2) It is a local growth law, not a lower bound in disguise: a lower bound $\chi(W_m^{\otimes j})\ge m^{2+\epsilon}$ at some height $\le C\log m$ makes it vacuous above that height but says nothing about gains below. (3) In the world where [[S0023]] fails, [[S0629]] makes the tower polynomial at infinitely many sizes, so the geometric-mean gain up to height $C\log_2m$ is at most $2^{(1+\epsilon)/C+o(1)}$; TG is exactly what fails there. (4) Gains can be $1$ for tensor powers of small magic states ($\chi(T^{\otimes2})=\chi(T)=2$), so TG is specific to $W_m$ with $m$ large. (5) It is MW$(\theta)$ ([[S33303]]) at $\theta=0$ with constant $1+\delta$, restricted to the tower. Novelty against the full INDEX not checked (no Grep).

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.3.

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
