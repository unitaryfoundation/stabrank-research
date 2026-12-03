---
id: S44540
aliases: [S44540]
kind: question
title: Q IN-FID - does every unit vector of a span of k stabilizer states have overlap at least A^(-1) k^(-C) with a stabilizer state lying in that span
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S42120-in-span-fidelity
uses: [S0001]
related: [S42120, S43822, S43823, S43021, S43820, S43742]
proofs: []
referees: []
superseded_by:
tags: [conditioning, extent, rank-extent, question, open]
lean:
statement_sha: d8078afac4da462d
---

## Statement

Are there constants $A\ge1$ and $C\ge0$ such that for every $n\ge1$, all unit stabilizer states $\phi_1,\dots,\phi_k$ on $n$ qubits ($k\ge1$) with span $W$, and every unit vector $u\in W$, some unit stabilizer state $s$ lying in $W$ has $|\langle s|u\rangle|^2\ge A^{-1}k^{-C}$?

## Description

**In-span fidelity.** Write $F_W(u)=\max\{|\langle s|u\rangle|^2:s\text{ a unit stabilizer state in }W\}$ for unit $u\in W$. IN-FID asks for $F_W\ge A^{-1}k^{-C}$ on every stabilizer span of size $k$.

**Where it sits.**
- It is implied by IN-SPAN [[S43822]] with degree $C+1$ (S44542).
- It implies [[S42120]] with the same constants (S44541), and so the goal [[S41800]] through [[S42121]].
- It is the in-span form of the fidelity question [[S43021]]: the fidelity is taken only over stabilizer states of the span, so IN-FID is stronger than a positive answer to [[S43021]] for vectors of rank $k$.
- By S44541(1), IN-FID is equivalent to polynomial *in-span extent*: every $v\in W$ is $\sum c_ss$ over stabilizer states $s\in W$ with $(\sum|c_s|)^2\le Ak^C\|v\|^2$.

**What is known.**
- On linearly independent closed lists ([[S43820]]) it agrees with IN-SPAN up to one degree (S44543). So closed lists with small Gram eigenvalue refute it exactly as they refute IN-SPAN.
- Stars of product words over the closed pair (card S44220 of pending PR 133, named here only) force $C\ge1$.
- Whether [[S42120]] implies IN-FID is open.

Notes: `attacks/auto-S42120-in-span-fidelity/README.md`.

## History

- 2026-12-03 stated by agent B (claim S42120, PR 141).
