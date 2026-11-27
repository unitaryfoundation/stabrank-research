---
id: S4575
aliases: [S4575]
kind: theorem
title: The real full-support rank of delta_0 is exactly 7 on five bits and on six bits
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S4524, S4532, S4570, S4572]
assumes: []
concludes: []
related: [S2322, S4522, S4523]
proofs: [attacks/round40-conditioning/M04-note.md]
referees: [attacks/round40-conditioning/referee-U09.md]
superseded_by:
tags: [round40, exact, small-n, real-phases, delta-0]
lean:
statement_sha: ff76f1be7f291cf6
---

## Statement

For $h\in\{5,6\}$, $\delta_0$ on $\mathbb F_2^h$ is a linear combination of $7$ real quadratic phases $(-1)^{f}$ and not of $6$. Every real 7-term decomposition at $h=6$ with coefficients in $\frac18\mathbb Z_{>0}$ (after $\phi_j(0)=1$) is, up to a phase factor, $8\delta_0=2+\sum_j(-1)^{f_j}$ with $F$ one of the two maps of S4572.

## Description

This settles the values left open in S4524 and the small computation in the round 39 close-out, by hand. Hadamard's inequality gives $\det M=32D$, $|D|\le6$, and cofactors $16C_j$, $|C_j|\le3$, so $c_j=C_j/(2D)$. S4570 forces $8\mid N$, hence $N=8$. So the six coefficients are nonzero integers $n_j$ with $|n_j|\le3$, sum 8. Parity leaves ten non-positive patterns and two positive ones. Each dies from the identity $\sum_ln_lf_l'=4$ off $0$: by a residue mod 3 or by parity, one gets a quadratic equal to $1+\delta_0$, a product $(1+g)(1+g')=\delta_0$, of degree at most 4, or two equal phases. The positive patterns are excluded by S4570 and S4572 at $h=6$, and directly at $h=5$.

## Evidence

`attacks/round40-conditioning/M04-note.md`, Theorem 6.1.

## History

- 2026-10-31 created in round 40 by agent M04.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U09.md`): Correct. Hadamard gives $N=8$, $\lvert n_j\rvert\le3$. Twelve patterns recounted, each kill rechecked. $h=6$ also follows from $h=5$ by restriction. Last clause rests on new card S4572. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
