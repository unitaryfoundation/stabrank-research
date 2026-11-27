---
id: S38190
aliases: [S38190]
kind: conjecture
title: Conj TG' - capped tower growth - chi(W_m^(x)(j+1)) >= min((1+delta) chi(W_m^(x)j), m^(2+eps)) for all j <= 3 log2 m / log2(1+delta); weaker than TG (S38019), same use
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38019, S38191, S38192, S38018, S38020, S37700, S0350, S0023]
proofs: []
referees: []
superseded_by:
tags: [W-state, tower, product, layer-induction, open]
lean:
statement_sha: 07e9d0c15a1975a9
---

## Statement

There are $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for every integer $m\ge m_0$ and every integer $j$ with $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$,
$$\chi\big(W_m^{\otimes(j+1)}\big)\ \ge\ \min\Big\{(1+\delta)\,\chi\big(W_m^{\otimes j}\big),\ m^{2+\epsilon}\Big\}.$$

## Description

The form of TG ([[S38019]]) without its case hypothesis. TG demands a factor $1+\delta$ at every height $j$ with $\chi(W_m^{\otimes j})<m^{2+\epsilon}$, including the last step below the cap, where the next value may already exceed $m^{2+\epsilon}$ by less than the factor $1+\delta$ (a tower with $\chi(W_m^{\otimes j})=m^{2+\epsilon}-1$, $\chi(W_m^{\otimes(j+1)})=m^{2+\epsilon}$ violates TG at that $m$ and is harmless for the goal). TG$'$ only asks the tower to grow by $1+\delta$ or to reach the cap. TG implies TG$'$, and TG$'$ implies the goal [[S0023]] by the same proof as [[S38020]] ([[S38191]]).

Known part: [[S37700]] proves the inequality whenever $\chi(W_m^{\otimes j})\le m^{4/3}2^{-C\sqrt{\log m}}$ ($C$ depending on $\delta$, $m\ge m_0(\delta)$); open at most for $\chi(W_m^{\otimes j})\in[m^{4/3-o(1)},m^{2+\epsilon})$.

Restatement check. (1) No size hypothesis; the cap is inside the minimum and can only weaken the demand. (2) Not implied by [[S0023]] or [[S0622]]: every transfer runs $\chi(W_m^{\otimes k})\le\chi(D^{km}_k)\le\chi(T^{\otimes(4km-4)})$, so lower bounds on $T$ or $D$ say nothing about the tower. (3) Implied by $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$ for all large $m$ ([[S38192]], via TG). (4) False in the world where [[S0023]] fails ([[S0629]]). (5) A version uniform over all $\Phi\ne0$ in place of $W_m^{\otimes j}$ and without the cap would give $\chi(T^{\otimes N})\ge2^{\Omega(N/m)}$; a proof must use the cap or the bounded height. (6) Consistent with every known upper bound: all known decompositions of the tower (products, spread, box) multiply by about $m/2$ per factor. Calibration: the unbalanced analogue $\chi(W_a\otimes W_b)\ge(1+\delta)\chi(W_b)$ for large $b$ is the open slope question $\lambda(a)>\frac12$ ([[S0350]]).

## Evidence

`attacks/round57-layer-three/16-referee-11.md`, §1.3 and §3.

## History

- 2026-11-23 created in round 57 by the referee of line 11 (file 16).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
