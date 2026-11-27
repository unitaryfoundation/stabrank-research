---
id: S38292
aliases: [S38292]
kind: conjecture
title: Conj MT_a - adding floor(log_a m) copies of W_a to W_m^(x)j multiplies the rank by 1+delta or reaches m^(2+eps); implies TG' (S38293)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38293, S38190, S38291, S0350, S38290]
proofs: []
referees: []
superseded_by:
tags: [W-state, tower, small-blocks, open]
lean:
statement_sha: 7527e82ddaad2feb
---

## Statement

Fix an integer $a\ge3$. There are $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for every integer $m\ge m_0$ and every integer $j$ with $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$, with $k=\lfloor\log_am\rfloor$,
$$\chi\big(W_m^{\otimes j}\otimes W_a^{\otimes k}\big)\ \ge\ \min\Big\{(1+\delta)\,\chi\big(W_m^{\otimes j}\big),\ m^{2+\epsilon}\Big\}.$$

## Description

A reformulation of TG$'$ ([[S38190]]) with constant-size magic factors: by merging ([[S38290]](c)), $\chi(W_m^{\otimes j}\otimes W_a^{\otimes k})\le\chi(W_m^{\otimes(j+1)})$, so MT$_a$ implies TG$'$ ([[S38293]]). It is *stronger* than TG$'$, not weaker. It follows from a per-factor gain of only $1+\frac{c}{\ln m}$: if $\chi(\Psi\otimes W_a)\ge\min\{(1+\frac c{\ln m})\chi(\Psi),m^{2+\epsilon}\}$ for every $\Psi=W_m^{\otimes j}\otimes W_a^{\otimes i}$, $0\le i<k$, then MT$_a$ holds with $\delta=\frac{c}{2\ln a}$ ($k\ge\frac{\ln m}{2\ln a}$ for $m\ge a^2$; monotonicity keeps the cap once reached). Compare [[S0350]] at $a$ ($\lambda(a)>\frac12$): one factor $W_a$ over the base $W_b$, constant gain. Through basis maps the two bases do not transfer ([[S38290]](d)). With the base removed and no cap, MT$_a$ would be an exponential lower bound for $W_a^{\otimes i}$; the cap and a base of rank $\ge m^{4/3-o(1)}$ are what separate it from that. Restatement check: true if tensor products of $W$ states have multiplicative rank; not implied by any known bound; the junk-code bound $\chi(W_3^{\otimes k})\le8\varphi^k$ (round 57, `cards-13/S38090`) caps the possible gain at $a=3$ by $8m^{\log_3\varphi}$, far above $1+\delta$.

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.3(c).

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
