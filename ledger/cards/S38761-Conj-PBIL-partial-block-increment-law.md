---
id: S38761
aliases: [S38761]
kind: conjecture
title: Conj PBIL (partial-block increment law) - below the cap, whenever f(c) = chi(W_m^j x W_c) <= 2 chi(W_m^j) with m/2+1 <= c <= m, removing some r block qubits drops f by at least c0 r chi(W_m^j)/m; implies TG' (S38763)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38763, S38762, S38725, S38726, S38190, S37700, S37703, S37704, S38721]
proofs: []
referees: []
superseded_by:
tags: [W-tower, partial-block, increment-law, conjecture]
lean:
statement_sha: 9694a77aab55ccf2
---

## Statement

There are $c_0>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all integers $m\ge m_0$ and $j\ge1$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, writing $\Psi=W_m^{\otimes j}$, $g=\chi(\Psi)$ and $f(c)=\chi(\Psi\otimes W_c)$, the following holds: for every integer $c$ with $\frac m2+1\le c\le m$ and $f(c)\le2g$ there is an integer $r$ with $1\le r\le c-1$ and $f(c)-f(c-r)\ge c_0\,r\,g/m$.

## Description

A pure rank statement about partial blocks: no decomposition, no map. Proposed by referee 05 (`attacks/round59-bk-star/05-referee-04.md` §1.6) as the weakest per-stage intermediate found in round 59. It replaces BK$^*$ (S38501) as the round's working target, because BK$^*$ restricted to stall steps is TG$'$ by a tautology (S38721).

The referee states the range as $r\le c-\frac m2+1$ and notes that $r\le c-1$ suffices for the telescoping, since only $f(b_s)\ge g$ at the last stage $b_s\ge1$ is used, by contracting with $\langle e_1|$. This card uses the relaxed range, which is the weaker statement. Caveat: with $r$ up to $c-1$, PBIL at a single $c$ follows from partial-block growth $f(c)\ge(1+c_0\frac{c-1}m)g$, i.e. TG$'$ with a new block of $c\ge\frac m2+1$ qubits. So the large-$r$ end is TG$'$-like, and the content of PBIL as a *per-stage* target is its small-$r$ end: a per-coordinate increment $c_0g/m$ under moves on $r=O(1)$ block qubits, restarting from a fresh optimal decomposition at each stage.

Calibration: PBIL holds at steps with $g\le m^{4/3}2^{-C\sqrt{\log m}}$ (S37700/S37704 descent; referee 05 §1.6 calibration of SML, which implies PBIL). For $g>m^2/(4c_0)$ the demanded drop per two coordinates exceeds $\frac m2$, so single-cluster certificates cannot supply it (S37853). The TG$'$-scale analogue of round 57's SM (S37703).

Restatement checks.
1. Not TG$'$ in disguise: it constrains every intermediate partial block, and TG$'$ does not imply it.
2. It is vacuously true at a step where $f(\lceil m/2\rceil+1)>2g$, so it lies between TG$'$ and half-block doubling.
3. The $T$-analogue (blocks $T^{\otimes b}$) is not asked; $W_c$ for $c<m$ is a W state of a smaller block, so the statement uses W structure through Lemma D0 (monotonicity of $f$ and $f(c)\ge g$).

## Evidence

`attacks/round59-bk-star/05-referee-04.md` §1.6 (PBIL, the chain lemma, calibration).

## History

- 2026-11-23 carded by the round-59 coordinator from the proposal of referee 05 (which was not allowed to create new conjecture cards).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
