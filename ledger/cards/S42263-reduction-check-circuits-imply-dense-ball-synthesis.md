---
id: S42263
aliases: [S42263]
kind: theorem
title: Q CHECK implies Q DENSE with tau = 4a + 2b - two-way checks cost two T states each in the positive model
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42086-and-count-ball
uses: [S42087, S42261]
assumes: [S42262]
concludes: [S42084]
related: [S42085, S42086, S42264]
proofs: [attacks/auto-S42086-and-count-ball/README.md#03-weighted-check]
referees: [attacks/auto-S42086-and-count-ball/referees.md#04-referee-s42261-s42263-s42264-s42265]
tags: [T-state, T-count, reduction]
statement_sha: 46b323a63f2536e7
---

## Statement

If a nondeterministic XOR-AND circuit (as in [[S42086]]) with $m$ product gates that are not checks and $c$ checks (as in [[S42262]]) accepts $S\subseteq\mathbb F_2^K$, then some vector $\sum_xW(x)|x\rangle$ with $W(x)>0$ for $x\in S$ and $W(x)=0$ for $x\notin S$ is the output (up to a nonzero scalar) of a circuit of Clifford gates, stabilizer ancillas and Pauli postselections applied to $|T\rangle^{\otimes(4m+2c)}$. Consequently a yes to [[S42262]] with constants $(a,b,\varepsilon)$ is a yes to [[S42084]] with $(\tau,\varepsilon)=(4a+2b,\varepsilon)$.

## Description

Proposition 5 of the proof file. Run the simulation of [[S42087]] with one AND state per non-check gate, and for each check consume one copy of $|\chi\rangle=2|00\rangle+\sqrt2|01\rangle+\sqrt2|10\rangle$ ([[S42261]], two $T$) by CNOTs $a_k\to a'$, $b_k\to b'$ and $\langle0|$ postselections of $a',b'$: this multiplies the branch amplitude by $\chi(a_k,b_k)$, which is $0$ exactly when $a_kb_k=1$ and positive otherwise. All weights are nonnegative, so the final $\langle+|$ postselections sum over $y$ without cancellation and the support is exactly $S$. The consequence: $0.02298134-\varepsilon>0.014(4a+2b)$ is the inequality of [[S42262]]. [[S42084]] asks for $\tau>0$: if $a=b=0$ (excluded anyway by [[S42264]]) take any small $\tau>0$ with $0.014\tau<0.02298134-\varepsilon$.

## Evidence

`attacks/auto-S42086-and-count-ball/README.md#03-weighted-check`, Proposition 5 and Corollary.

## History

- 2026-12-02 Proved by agent D (pull request 44); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42086-and-count-ball/referees.md#04-referee-s42261-s42263-s42264-s42265`), fresh-context subagent: Correct (CNOT direction wire to gadget, factor $\chi(a_k,b_k)$ zero exactly when the check fails, all weights nonnegative, $4m+2c$ copies, $\tau=4a+2b$). Minor: $\tau>0$ when $a=b=0$, handled in the Description. Status set to refereed.
