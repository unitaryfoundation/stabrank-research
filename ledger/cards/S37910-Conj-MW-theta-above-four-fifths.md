---
id: S37910
aliases: [S37910]
kind: conjecture
title: product law MW(theta) with some theta > 4/5 - chi(W_a (x) D^b_2) >= c a^theta chi(D^b_2) for all 1 <= a <= b, with a threshold on theta
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0004]
assumes: []
concludes: []
related: [S33303, S33306, S37660, S37666, S37664, S37911, S0622]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, product, multiplicativity, open]
lean:
statement_sha: 3f455df866465197
---

## Statement

There are $\theta\in(\frac45,1]$ and $c>0$ such that $\chi(W_a\otimes D^b_2)\ge c\,a^\theta\chi(D^b_2)$ for all integers $1\le a\le b$ with $b\ge2$.

## Description

The exact hypothesis of the reduction [[S37660]] (MW$(\theta)$, $\theta>\frac45$, plus the proved second layer [[S37385]] gives [[S0622]] at $k=3$). It is [[S33303]] with the existential range of $\theta$ cut down from $(0,1]$ to $(\frac45,1]$: it implies S33303, and it is implied by [[S33306]] (MW(1)). It exists as a separate card because S33303 itself does **not** give S0622 through S37660 (MW$(\theta)$ with $\theta\le\frac45$ and $\chi(D^b_2)\ge b^{6/5-o(1)}$ give only $n^{\theta+6/5-o(1)}\le n^{2-o(1)}$); a reduction card with `assumes: [S33303]` and `concludes: [S0622]` would let build.py report S0622 reached from a proof of S33303 at small $\theta$.

Only the balanced shapes $a=\lfloor n/2\rfloor$, $b=\lceil n/2\rceil$ are used by S37660. The sharing law [[S37665]] implies it ([[S37666]]). Caveats: the relative calibration ($a^\theta$ times $\chi(D^b_2)$) asks for more than S0622 needs when $\chi(D^b_2)\gg b^{6/5}$; the absolute sharing law [[S37911]] is the weaker target. Uniform-in-$\Phi$ proofs: see [[S37664]](b) and the regime-aware form [[S37914]].

## Evidence

`attacks/round57-layer-three/08-referee-01.md`, Section 1.1 (the defect of `assumes: [S33303]` in S37660).

## History

- 2026-11-23 created in round 57 by the referee of line 01 (file 08).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
