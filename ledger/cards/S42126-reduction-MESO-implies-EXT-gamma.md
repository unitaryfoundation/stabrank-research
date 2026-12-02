---
id: S42126
aliases: [S42126]
kind: theorem
title: reduction - MESO (S42125) with exponent eps implies EXT_gamma (S39565) for every gamma > (1-eps)/(2-eps)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S39565-square-rank
uses: [S0001, S2301, S42124]
assumes: [S42125]
concludes: [S39565]
related: [S42127, S41811]
proofs: [attacks/auto-S39565-square-rank/01-square-rank-transfer.md]
referees: [attacks/auto-S39565-square-rank/02-referee-S42124-S42126-S42127.md, attacks/auto-S39565-square-rank/03-referee-S42124-S42126-S42127.md]
superseded_by:
tags: [extent, rank-extent, reduction]
lean:
statement_sha: 8a19831131aaddcc
---

## Statement

Assume [[S42125]] holds with constants $\epsilon\in(0,1)$ and $C>0$. Then for every $\gamma\in\big(\frac{1-\epsilon}{2-\epsilon},\frac12\big)$ there is $C'$ such that every nonzero vector $|v\rangle$, on any number of qubits, with $\chi(|v\rangle)\le K$ satisfies $\xi(|v\rangle)\le2^{C'K^\gamma}\||v\rangle\|^2$ for all $K\ge1$. In particular [[S39565]] holds.

## Description

Apply [[S42124]] with $r=\lceil K^{1/(2-\epsilon)}\rceil$ and $d=\lfloor(4r-6)\log_2(2K)\rfloor$. Then $d\ge r$, so $K\le d^{2-\epsilon}$ and [[S42125]] bounds $M(K,d)\le2^{Cd^{1-\epsilon}}$ with $d^{1-\epsilon}\le8K^{\gamma_0}\log_2(2K)$, $\gamma_0=(1-\epsilon)/(2-\epsilon)$, while $\lfloor K/r\rfloor\le K^{\gamma_0}$. So $\log_2(\xi/\|v\|^2)\le\log_2(2K+1)+8CK^{\gamma_0}\log_2(2K)+K^{\gamma_0}+1$; small $K$ are covered by [[S2301]](3). Through [[S41811]] the conclusion gives the fixed-error goal [[S41800]].

## Evidence

`attacks/auto-S39565-square-rank/01-square-rank-transfer.md`, Corollary 5.

## History

- 2026-12-02 proved by agent C (claim S39565, PR 20).
- 2026-12-02 refereed: two independent referees, both Correct (files 02 and 03). The remark on [[S41800]] through [[S41811]] in the Description is outside the Statement.
