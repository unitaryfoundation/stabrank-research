---
id: S38299
aliases: [S38299]
kind: conjecture
title: Conj PG - polynomial-gain law - r_(j+1) >= min((1 + c m^(-theta)) r_j, m^(2+eps)) for j <= m^theta log2^2 m, theta < eps/2; implies TG'' (S38300) hence the goal; open window [m^(4/3+2 theta/3-o(1)), m^(2+eps))
status: stated
priority: parked
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38300, S38297, S38298, S38190, S38296, S38294, S0023]
proofs: []
referees: []
superseded_by:
tags: [W-state, tower, increment-law, cross-height, open]
lean:
statement_sha: 1eb499a3a1df1c87
---

## Statement

There are $\epsilon\in(0,1]$, $\theta\in[0,\frac\epsilon2)$, $c\in(0,1]$ and $m_0$ such that for every integer $m\ge m_0$ and every integer $j$ with $1\le j\le\lceil m^\theta\rceil\log_2^2m$,
$$\chi\big(W_m^{\otimes(j+1)}\big)\ \ge\ \min\Big\{\big(1+c\,m^{-\theta}\big)\,\chi\big(W_m^{\otimes j}\big),\ m^{2+\epsilon}\Big\}.$$

## Description

The per-step form of TG$''$ ([[S38297]]): a relative gain of only $c\,m^{-\theta}$ per added $W_m$ block, at heights up to $m^\theta\log^2m$. It implies [[S38297]] with $\delta=c$ ([[S38300]]), hence [[S0023]] ([[S38298]]); [[S38190]] implies it (gain $1+\delta$ until the cap, reached by height $O(\log m)$ in the proof of [[S38191]], monotonicity after). In additive form it asks $\chi(W_m^{\otimes(j+1)})-\chi(W_m^{\otimes j})\ge c\,m^{-\theta}\chi(W_m^{\otimes j})$ below the cap. **Known part:** the additive product descent ([[S37700]] as used in [[S38296]], $\ell=1$) gives an increment $\ge m^2/(32D_m)=m^{2}\chi^{-1/2}2^{-O(\sqrt{\log m})}$ at a stagnating step, which suffices while $\chi(W_m^{\otimes j})\le m^{4/3+2\theta/3-o(1)}$. **Open window $[m^{4/3+2\theta/3-o(1)},m^{2+\epsilon})$**, bottom at most $m^{4/3+\epsilon/3}$; it does not close.

Restatement check. (1) Weaker than [[S38190]] and still gives [[S0023]] through [[S38018]]. (2) Not implied by the cross-height relations of [[S38294]] (profile with $\kappa>\frac{2\theta}3$ violates it). (3) At the top of the window the needed increment per block is $>c\,m^{2+\epsilon/2}$, superquadratic, while certified cluster descents give $O(m^2)$ per block (round 57, `cards-06/S37853`) and flattenings are additive ([[S38295]]): a proof needs a mechanism on twisted near-full terms (round 58, lines 01 and 03). (4) False if [[S0023]] fails. (5) The $\log_2^2m$ in the height range is only there to cover $\lceil m^\theta\rceil\cdot s+\lceil m^\theta\rceil$ steps of [[S38297]]; any $\omega(\log m)$ factor would do.

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md` **partial**: multi-block summed descent ([[S40523]]) raises the multi-step growth threshold over ell = ceil(m^theta) blocks to m^(4/3 + 4theta/3 - o(1)), while single-step gains remain capped by [[S37853]] and total-qubit descents by [[S40524]].
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/09-tdac-dense-clusters-and-tower-window.md` **partial**: [[S40727]] settles low-directional-diversity stalls across the entire window via non-NORM-BASED D_B^avg > ell m / 4300 and NORM-BASED D_B^* >= (ell m)^2 K^(-1/2-o(1)), while [[S40840]] blocks purely closure-based dense forcing for high-diversity stalls.

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
