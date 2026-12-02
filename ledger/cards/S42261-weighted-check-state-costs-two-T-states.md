---
id: S42261
aliases: [S42261]
kind: computation
title: the weighted check state 2|00>+sqrt2|01>+sqrt2|10> is an output on two T states, and no vector with support {00,01,10} is an image of one
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42086-and-count-ball
uses: [S0001, S42260]
related: [S42087, S42260, S42263]
proofs: [attacks/auto-S42086-and-count-ball/README.md#03-weighted-check, attacks/auto-S42086-and-count-ball/stab_contract.py]
referees: [attacks/auto-S42086-and-count-ball/referees.md#04-referee-s42261-s42263-s42264-s42265]
tags: [T-count, T-state, computation]
statement_sha: 743bd07ad1c883b3
---

## Statement

With $|T\rangle=|0\rangle+e^{i\pi/4}|1\rangle$ and postselected-Clifford images as in [[S42260]] (a vector $\psi\propto(\langle\phi|\otimes I)C(|T\rangle^{\otimes k}\otimes|0\rangle^{\otimes a})$ for a Clifford $C$ and a stabilizer state $\phi$): the vector $2|00\rangle+\sqrt2|01\rangle+\sqrt2|10\rangle$ is a postselected-Clifford image of $|T\rangle^{\otimes2}$, and no vector whose support is exactly $\{00,01,10\}$ is a postselected-Clifford image of $|T\rangle^{\otimes1}$.

## Description

Lemma 3 of the proof file: with $G(a,b,y)=2y-(y\oplus a)-(y\oplus b)$ (bits as integers), $\sum_y\omega^{G(a,b,y)}=\omega^{-(a+b)}+\omega^{a+b}=2\cos(\pi(a+b)/4)$, which is $2,\sqrt2,\sqrt2,0$. The phase $\omega^G$ is an $S$ on $y$ and two $T^\dagger$ on linear forms, one $|T\rangle$ each by postselected teleportation; postselecting $y$ on $\langle+|$ gives the state. It is the 4-$T$ AND gadget of [[S42087]] with its terms $y$ and $y\oplus a\oplus b$ replaced by the Clifford term $2y$.

Lemma 4: exhaustive over the 1080 stabilizer vectors on 3 qubits (`stab_contract.py 1 three support`, no hit). Controls: the same support is reached 384 times from $|T\rangle^{\otimes2}$ and 27648 times from $|T\rangle^{\otimes3}$.

Reading. The uniform check state $|00\rangle+|01\rangle+|10\rangle$ needs four $T$ ([[S42260]]); with unequal positive weights two suffice. In the route through [[S42084]] only the support matters, so a two-way check gate costs two $T$ ([[S42263]]).

## Evidence

`attacks/auto-S42086-and-count-ball/README.md#03-weighted-check`, Lemmas 3 and 4; script `stab_contract.py` in support mode (`k target support`), run through `scripts/run_capped.py --gib 2`.

## History

- 2026-12-02 Proved by agent D (pull request 44), prompted by the Gap in the referee report on [[S42260]]; awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42086-and-count-ball/referees.md#04-referee-s42261-s42263-s42264-s42265`), fresh-context subagent: Correct (phase identity on all eight $(a,b,y)$, one $T$ per $T^\dagger$ term, support threshold by the norm bound in $\mathbb Q(\zeta_8)$; the one-$T$ case also by hand: with $k=1$ no amplitude cancels, so the support is affine and never has 3 points). Minor: `uses` lacked [[S42260]], added. Status set to refereed.
