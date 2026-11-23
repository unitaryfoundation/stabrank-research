---
id: S37384
aliases: [S37384]
kind: theorem
title: cheap clusters at every term - if pi_u >= 2k H_k (2 + ln k) + k + 1 then one block Pauli fixes u and k further terms (Prim cluster of spanning-tree weight at most k H_k (2 + h_k))
status: refereed
priority: high
date: 2026-11-23
round: attacks/round56-milestone
uses: [S37383, S37381, S37382, S36780]
assumes: []
concludes: []
related: [S37385, S37304, S37025, S37020, S35821, S1125]
proofs: [attacks/round56-milestone/04-many-centres.md]
referees: [attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md]
superseded_by:
tags: [W-state, product, Lagrangian-distance, cluster, spanning-tree, polynomial, NORM-BASED, second-layer]
lean:
statement_sha: 361c1df030e2e049
---

## Statement

Setting and notation of S37382 and S37383. Let $u\in T$ and $k\ge1$ an integer with $\pi_u\ge kH_k(2+2h_k)+k+1$, where $h_k=\sum_{i=1}^k\frac1i$ (implied by $\pi_u\ge2kH_k(2+\ln k)+k+1$). Then some Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $u$ and at least $k$ further elements of $T$.

## Description

Prim's algorithm from $u$ for $k$ steps. Each Prim set $S_i$ ($i<k$) is admissible in the sense of S37383: before a step longer than $s$ the set is a union of $\mathcal G_s$-components, so $C_s(u)\subseteq S_i$ and S37383 bounds every step by $(i+1)H$; and Prim never takes a second step longer than $s$ before exhausting the $\mathcal G_s$-component it entered, so the steps longer than $s$ number at most $1+(i+2)/(\lfloor s/H\rfloor+1)$, and the total weight is $\le kH(2+h_k)=:\Gamma_k$, which also keeps every new point within distance $\Gamma_k$ of $u$ (so its block projection stays $\ge P_k$). S37381 with $Y=S_k$ then gives the block Pauli. The cluster size is $k\approx\pi_u/(2H\ln\pi_u)$: exponent $\beta=1$ up to the logarithm in the notation of S37023/S37025, against $\beta=1/\log_244\approx0.183$ from Theorem M with ULL (S37304). With the R5 move S35821 this is a move of rate $\approx\pi/(2H\ln\pi)$ at any term of large block projection, not only at a top term. NORM-BASED through S37382.

## Evidence

`attacks/round56-milestone/04-many-centres.md`, Section 1.5 (Theorem CC).

## History

- 2026-11-23 created in round 56 by line 04 (many centres).
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md (fixes listed there).
