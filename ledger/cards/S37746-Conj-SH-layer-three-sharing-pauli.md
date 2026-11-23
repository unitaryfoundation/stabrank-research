---
id: S37746
aliases: [S37746]
kind: conjecture
title: SH(theta) - every optimal decomposition of W_a (x) W_b (x) W_c with a,b,c in [m/2, m] has a single-block Pauli (two X-ones in one block) fixing c_0 m^theta terms; theta > 1 gives the superquadratic third layer
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S0622, S37743, S37745, S37747, S37742]
proofs: []
referees: []
superseded_by:
tags: [third-layer, W-state, product, Pauli-projection, structure]
lean:
statement_sha: f2399e1d311a82d5
---

## Statement

For a real $\theta>0$, SH$(\theta)$ is the assertion: there are $c_0>0$ and $m_0$ such that for every $m\ge m_0$ and all integers $a,b,c\in[\lceil m/2\rceil,m]$, every decomposition $T$ of $W_a\otimes W_b\otimes W_c$ (blocks $A,B,C$) with $|T|=\chi(W_a\otimes W_b\otimes W_c)$ admits a Hermitian Pauli operator $Q$ whose $X$-part has at least two ones in one of $A,B,C$ and with $|\{t\in T:Qt=t\}|\ge c_0m^\theta$.

## Description

The move form of the superquadratic third layer: by the R5 move it gives $\chi(W_m^{\otimes3})\ge\frac{c_0}4m^{1+\theta}$ (S37747). Restatement check (file §1.7): no size hypothesis on $T$; not implied by any lower bound on $\chi(W_m^{\otimes3})$; not vacuous; product decompositions satisfy SH$(2)$ ($X_1X_2$ on a pair fixes $\lceil b/2\rceil\lceil c/2\rceil$ terms). Known: the closure (Theorem CC, S37384) gives a block Pauli fixing only $\lesssim m/\Lambda(K)$ terms per stage, and every Lemma-P or CC certificate fixes $\le\pi\le m$ terms (S37742), so no $\theta\ge1$ is known. Sufficient structures: a cluster of $\gtrsim m^\theta$ terms of spanning-tree cost $\le\pi-6$ (S37743), or $\gtrsim m^\theta$ terms sharing a block factor $\alpha$ with a weight-2 direction (S37743, S37745). Analogous in form to NP (S36476, S36822) at layer 2.

## Evidence

`attacks/round57-layer-three/03-local-uncertainty.md` §1.7.

## History

- 2026-11-23 created in round 57 by line 03.
- 2026-11-23 universal SH kept with lowered priority (spread and box decompositions S37940, S37883 show sharing is not forced).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
