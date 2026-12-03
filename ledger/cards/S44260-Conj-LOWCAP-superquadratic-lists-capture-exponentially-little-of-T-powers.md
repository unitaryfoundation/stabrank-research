---
id: S44260
aliases: [S44260]
kind: conjecture
title: Conj LOWCAP - lists of n^(2+eps) stabilizer states capture less than 2^(-eta n) of T^n
status: stated
priority: high
date: 2026-12-03
round: attacks/auto-S43380-mc-capture-equivalence
uses: [S0040]
assumes: []
concludes: []
related: [S43380, S43381, S42940, S4552, S41800, S41583]
proofs: []
referees: []
superseded_by:
tags: [conjecture, capture, lower-bound, T-state, open]
lean:
statement_sha: fe7cefd79a5e0382
---

## Statement

Let $v=|T\rangle^{\otimes n}$. There are constants $\epsilon>0$ and $\eta>0$ such that for all sufficiently large $n$, every list of at most $n^{2+\epsilon}$ stabilizer states on $n$ qubits, with span $V$, satisfies $\|P_Vv\|^2<2^{-\eta n}$.

## Description

LOWCAP is goal-strength capture at exponentially small mass. In the notation of [[S0040]], it says $\mathrm{cap}_{n^{2+\epsilon}}(T^{\otimes n})<2^{-\eta n}$.

- It is equivalent, up to constants, to Conjecture MC ([[S43380]]): [[S44261]] and [[S44262]].
- It implies [[S41800]] directly, since $1-\delta^2>2^{-\eta n}$ for large $n$.
- It is implied by CAP_poly ([[S42940]], via [[S44263]]), hence by S42120, IN-SPAN and HF.
- It can hold only with $\eta<\beta=\log_2(1/\cos^2\frac\pi8)$: one product stabilizer state has mass $2^{-\beta n}$.
- At this mass, the chain theorem [[S4552]] gives lists of $\Omega(n^2/\log n)$ terms. LOWCAP asks for $n^{2+\epsilon}$.

It differs from TE ([[S41583]]), which is about mass $1-2^{-2Bm}$, close to $1$, and exponential term counts.

## Evidence

`attacks/auto-S43380-mc-capture-equivalence/README.md#01-equivalence`.

## History

- 2026-12-03 stated by agent C (claim S43380, PR 134, ids S44260-S44299).
