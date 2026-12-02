---
id: S42260
aliases: [S42260]
kind: computation
title: barrier - the AND state, the check state |00>+|01>+|10> and the B(3,1) gadget each need four T states as single postselected-Clifford images, so gate-by-gate gadgets cannot lower the AND threshold 0.4104
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42086-and-count-ball
uses: [S0001]
related: [S42084, S42086, S42087, S42088, S42161]
proofs: [attacks/auto-S42086-and-count-ball/README.md#01-gadget-cost, attacks/auto-S42086-and-count-ball/stab_contract.py]
referees: [attacks/auto-S42086-and-count-ball/referees.md#02-referee-s42260]
tags: [T-count, barrier, T-state, computation]
statement_sha: 08e11d67fca1e2df
---

## Statement

Call a vector $\psi$ on $n$ qubits a postselected-Clifford image of $|T\rangle^{\otimes k}$, $|T\rangle=|0\rangle+e^{i\pi/4}|1\rangle$, if $\psi\propto(\langle\phi|\otimes I)C(|T\rangle^{\otimes k}\otimes|0\rangle^{\otimes a})$ for a Clifford $C$ and a stabilizer state $\phi$. Then each of the AND state $\sum_{a,b\in\{0,1\}}|a,b,ab\rangle$ (equivalently CCZ), the check state $|00\rangle+|01\rangle+|10\rangle$, and the ball state $|000\rangle+|001\rangle+|010\rangle+|100\rangle$ is a postselected-Clifford image of $|T\rangle^{\otimes4}$, and none of them is a postselected-Clifford image of $|T\rangle^{\otimes k}$ for any $k\le3$.

## Description

Lemma 1 of the proof file: $\psi$ is an image of $|T\rangle^{\otimes k}$ iff $\psi(z)\propto\sum_x\omega^{|x|}S(x,z)$ for a stabilizer vector $S$ on $k+n$ qubits; images of fewer $T$ states are images of more. The case $k=3$ is decided by enumerating all stabilizer vectors on $3+n$ qubits (2423520 at 5 qubits, 315057600 at 6, the known counts): no image, best overlaps $0.99513$ (check state) and $\cos(\pi/8)$ (CCZ and ball state). Four suffice by [[S42087]], postselection of the AND output on 0, and the CNOTs $(a,b,p)\mapsto(a+p,b+p,p)$.

Reading. In the gate-by-gate route to [[S42084]] ([[S42087]]), a gadget is consumed once per gate and must be one term (two terms per gate give $2^m$ terms, beyond the $2^{o(K)}$ of [[S42085]]). This card prices the uniform gadgets only: a one-term gadget with uniform weights (up to Cliffords) costs exactly 4 $T$ for a product, a two-way check and the $B(3,1)$ ball. The route needs only the support of a gadget. With free weights the product and the ball still cost 4 ([[S42265]]), but a two-way check costs 2 ([[S42261]]), which gives the cheaper sufficient question [[S42262]] via [[S42263]].

## Evidence

`attacks/auto-S42086-and-count-ball/README.md#01-gadget-cost` (Lemmas 1, 2, table of Section 3); script `attacks/auto-S42086-and-count-ball/stab_contract.py`, runs `k target` = `2 tt` (positive control, 8 exact hits), `2 three`, `3 three`, `3 ccz`, `3 w3`, through `scripts/run_capped.py --gib 2`. Stabilizer nullity (Beverland, Campbell, Howard, Kliuchnikov, arXiv:1904.01124) gives at least 3 for CCZ; whether that paper proves 4 under postselection was not checked.

## History

- 2026-12-02 Computed by agent D (claim pull request 44); awaiting a referee.
- 2026-12-02 referee (`attacks/auto-S42086-and-count-ball/referees.md#02-referee-s42260`), fresh-context subagent: Correct (Lemmas 1, 2, enumeration form, injectivity, counts against the closed form, contraction, zero filter, positive control count 8 by hand, targets and the four-$T$ constructions). Gap in the Reading only (weighted gadgets not tested); the Reading was rewritten and the weighted cases are [[S42261]] and [[S42265]]. Two minor wording issues fixed in the proof file. Status set to refereed.
