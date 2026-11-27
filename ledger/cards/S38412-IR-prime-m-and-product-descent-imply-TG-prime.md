---
id: S38412
aliases: [S38412]
kind: theorem
title: IR'_m (S38411) with the product descent S37700 implies TG' (S38190), hence the goal S0023
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38255, S37700]
assumes: [S38411]
concludes: [S38190]
related: [S38410, S38256, S38191, S0023]
proofs: [attacks/round58-tower-growth/05-referee-01.md]
referees: []
superseded_by:
tags: [W-state, tower, reduction, re-signing, incoherence]
lean:
statement_sha: d6f5208a2328df5a
---

## Statement

If Conjecture S38411 holds with constants $\delta,\epsilon,m_0$, then there is $m_1=m_1(\delta)$ such that for every integer $m\ge\max(m_0,m_1,8)$ and every integer $j$ with $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$,
$$\chi\big(W_m^{\otimes(j+1)}\big)\ \ge\ \min\Big\{(1+\delta)\,\chi\big(W_m^{\otimes j}\big),\ m^{2+\epsilon}\Big\};$$
that is, S38190 holds with constants $\delta,\epsilon,\max(m_0,m_1,8)$.

## Description

Proof. Suppose it fails at $(m,j)$; $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)$, $K=\chi(W_m\otimes\Psi)<\min\{(1+\delta)g,m^{2+\epsilon}\}$. If $g\le m^{5/4}$: S37700 gives $K\ge(m^2g)^{2/5}2^{-c\sqrt{\log(mg)}}$ ($c$ absolute), and this is $\ge(1+\delta)g$ because $g^{3/5}\le m^{3/4}$ and $m^{1/20}\ge(1+\delta)2^{c\sqrt{\log(m^{9/4})}}$ for $m\ge m_1(\delta)$; contradiction. If $g>m^{5/4}$: S38255 turns an optimal decomposition of $W_m\otimes\Psi$ into a $\mathcal G$-reduced re-signing family of width $m$ with $K<\min\{(1+\delta)g,m^{2+\epsilon}\}$ members on which every Pauli is coherent at every pair on at most $5(K-g)<5\delta g$ members, contradicting S38411. $\square$

With S38191 (TG$'$ implies S0023) this places the goal behind S38411, which is implied by S38256 (so this card also re-proves S38410(b) for $m\ge\max(m_0,m_1,8)$).

## Evidence

`attacks/round58-tower-growth/05-referee-01.md`, §1.6.

## History

- 2026-11-23 created in round 58 by the referee of line 01 (file 05).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
