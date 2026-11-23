---
id: S38297
aliases: [S38297]
kind: conjecture
title: Conj TG'' - multi-step capped tower growth - r_(j+l) >= min((1+delta) r_j, m^(2+eps)) with l = ceil(m^theta), theta < eps/2; weaker than TG' (S38190), still implies the goal (S38298)
status: stated
priority: high
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38298, S38299, S38300, S38190, S38296, S38294, S38018, S0023]
proofs: []
referees: []
superseded_by:
tags: [W-state, tower, layer-induction, cross-height, open]
lean:
statement_sha: f141ddfebae2040e
---

## Statement

There are $\delta>0$, $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$ and $m_0$ such that for every integer $m\ge m_0$, with $\ell=\lceil m^\theta\rceil$ and $s=\lceil\frac{3\log_2m}{\log_2(1+\delta)}\rceil$, and every integer $j$ with $1\le j\le\ell s$,
$$\chi\big(W_m^{\otimes(j+\ell)}\big)\ \ge\ \min\Big\{(1+\delta)\,\chi\big(W_m^{\otimes j}\big),\ m^{2+\epsilon}\Big\}.$$

## Description

TG$'$ ([[S38190]]) asks a factor $1+\delta$ per added block; TG$''$ allows $m^\theta$ blocks per factor, and still implies [[S0023]] because the resulting height $O(m^\theta\log m)$ stays below $m^{\eta}$, $\eta<\frac\epsilon2$, of the height lemma [[S38018]] ([[S38298]]). TG$'$ implies TG$''$ with $\theta=0$ ([[S38298]]). Known part ([[S38296]]): the inequality holds, with factor $2$, whenever $\chi(W_m^{\otimes j})\le(m^{2+\theta})^{2/3}2^{-C\sqrt{\log m}}$; **open window $[m^{4/3+2\theta/3-o(1)},m^{2+\epsilon})$**, whose bottom is at most $m^{4/3+\epsilon/3}$. A per-step sufficient form is the polynomial-gain law [[S38299]].

Restatement check. (1) Weaker than TG$'$ for $\theta>0$; equal to it up to the height range at $\theta=0$. (2) Not implied by the relations listed in [[S38294]]: that profile violates TG$''$ for $\theta<\frac{3\kappa}2$. (3) At the top of the window a gain $\delta m^{2+\epsilon}$ is needed over $m^\theta$ blocks, i.e. more than $m^{2+\epsilon/2}$ per block, beyond the $O(m^2)$ per block of certified cluster descents (round 57, `cards-06/S37853`) and of flattenings ([[S38295]]). (4) False in the world where [[S0023]] fails (contrapositive of [[S38298]]). (5) Consistent with all known upper bounds (products multiply by about $m/2$ per block).

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.6 and §2.

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`).
