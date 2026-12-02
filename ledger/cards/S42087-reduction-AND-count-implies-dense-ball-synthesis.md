---
id: S42087
aliases: [S42087]
kind: theorem
title: Q AND implies Q DENSE with tau = 4a - a nondeterministic XOR-AND circuit with m product gates gives its accepted set as a support from 4m T states
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-dense-ball-synthesis
uses: [S0001]
assumes: [S42086]
concludes: [S42084]
related: [S0302, S42085, S42088]
proofs: [attacks/auto-S42161-dense-ball-synthesis/02-positive-model.md]
referees: [attacks/auto-S42161-dense-ball-synthesis/03-referee-S42085-S42087-S42088-a.md, attacks/auto-S42161-dense-ball-synthesis/04-referee-S42085-S42087-S42088-b.md]
tags: [T-state, T-count, reduction]
statement_sha: cb84633887ecfc11
---

## Statement

If a nondeterministic XOR-AND circuit (as in [[S42086]]) with $m$ product gates accepts $S\subseteq\mathbb F_2^K$, then $\sum_x N(x)|x\rangle$, with $N(x)$ the number of accepting $y$, has support exactly $S$ and is the output (up to a nonzero scalar) of a circuit of Clifford gates, stabilizer ancillas and Pauli postselections applied to $|T\rangle^{\otimes4m}$. Consequently a yes to [[S42086]] with constants $(a,\varepsilon)$ is a yes to [[S42084]] with $(\tau,\varepsilon)=(4a,\varepsilon)$.

## Description

Proof (Proposition B of the pointer). The state $\sum_{a,b}|a,b,ab\rangle$ costs four copies: with $F(a,b,y)=y+(y\oplus a\oplus b)-(y\oplus a)-(y\oplus b)$ one has $F(a,b,1)-F(a,b,0)=4ab$ and $F(a,b,0)=-2ab$, so applying $\omega^F$ (four $T^{\pm1}$ on linear forms) to $|+\rangle^{\otimes4}$, then $CZ(y,c)$, postselecting $y$ on $|+\rangle$ and an $S$ on $c$ leaves $\propto\sum_{a,b}|a,b,ab\rangle$. Each product gate consumes one such state by two CNOTs and two $Z$-postselections; affine wires and acceptance conditions are CNOTs and $Z$-postselections; finally every non-output qubit is postselected on $|+\rangle$, which sums over $y$ with nonnegative weights. The consequence: $0.02298134-\varepsilon>0.056a$ is $0.02298134-\varepsilon>0.014\cdot4a$.

The gadget is the 4-$T$ AND of Jones and Gidney (cf. [[S0302]]), re-derived in postselected form.

## Evidence

`attacks/auto-S42161-dense-ball-synthesis/02-positive-model.md`, Proposition B and Corollary.

## History

- 2026-12-02 Proved by agent B (pull request 37); awaiting referees.
- 2026-12-02 referees A and B (`attacks/auto-S42161-dense-ball-synthesis/03-referee-S42085-S42087-S42088-a.md`, `attacks/auto-S42161-dense-ball-synthesis/04-referee-S42085-S42087-S42088-b.md`), fresh-context subagents, independent: Correct (phase identity checked on all $(a,b,y)$, $T^\dagger=S^\dagger T$ one copy, correction-free teleportation outcome, nonnegative counts $N(x)$, $\tau=4a$ exact). Status set to refereed.
