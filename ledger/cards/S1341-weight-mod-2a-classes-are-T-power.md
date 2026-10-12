---
id: S1341
aliases: [S1341]
kind: proposition
title: weight classes mod 2^a (a >= 3) are T^n in disguise, and mod 3 classes are R_(2pi/3)^n in disguise
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1340]
related: [S0221, S0307, S0308, S0182]
proofs: [attacks/round29-depth/37-orthogonal-targets.md]
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [targets, T-state, transfer, round29]
lean:
statement_sha: 8c32a0cf1edf8f7f
---

## Statement

With $\omega=e^{i\pi/4}$, $\zeta=e^{2\pi i/3}$ and $R=\mathrm{diag}(1,\zeta)$: for every $n$ and $j$, $\chi(t_{8,j})\le4\chi(T^{\otimes n})+4$; for every $a\ge3$, $\chi(T^{\otimes n})\le2^a\max_j\chi(t_{2^a,j})$; and $\chi(t_{3,j})\le1+2\chi((R|+\rangle)^{\otimes n})$, $\chi((R|+\rangle)^{\otimes n})\le3\max_j\chi(t_{3,j})$.

## Description

Discrete Fourier expansion in the weight: $8\,t_{8,j}=\sum_{t<8}\omega^{-tj}\sum_x\omega^{t|x|}|x\rangle$, and $\sum_x\omega^{t|x|}|x\rangle$ is $2^{n/2}(\mathrm{diag}(1,\omega^t)|+\rangle)^{\otimes n}$: for odd $t$ a diagonal Clifford image of $T^{\otimes n}$ (since $\mathrm{diag}(1,\omega^t)=T\,S^{(t-1)/2}$), for even $t$ a stabilizer state. Conversely $T^{\otimes n}=2^{-n/2}\sum_j\omega^j\,t_{8,j}$ and each $t_{8,j}$ is a sum of $2^{a-3}$ classes mod $2^a$. Same for $q=3$ with $\zeta$ ($R^2=\bar R$, and complex conjugation preserves $\chi$). Consequence: mod-$2^a$ targets ($a\ge3$) carry exactly the difficulty of $T^{\otimes n}$, and $t_{3,j}$ that of the non-Clifford-hierarchy magic state $R|+\rangle$, whose exponent is within constants of $c_T$ by [[S0307]]. The sieve $t_{4,j}$ is a sum of four stabilizer states (rank $2$, [[S0182]]).

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` section 1, Equivalences (i), (ii).

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 refereed Correct by round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1341): the weight Fourier expansions mod 8, mod $2^a$ and mod 3 and all four inequalities re-derived; odd $t$ give $(S^{(t-1)/2})^{\otimes n}T^{\otimes n}$, even $t$ stabilizer states, $t=2$ mod 3 the conjugate of $t=1$. Status set to refereed.
