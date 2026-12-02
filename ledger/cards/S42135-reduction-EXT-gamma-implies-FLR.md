---
id: S42135
aliases: [S42135]
kind: theorem
title: reduction - Conjecture EXT_gamma (S39565) implies Conjecture FLR (S42132), via F(phi) >= 1/xi(phi)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42205-low-rank-test-vectors
uses: [S0001, S0040, S2301]
assumes: [S39565]
concludes: [S42132]
related: [S42120, S42125, S2305, S42133]
proofs: [attacks/auto-S42205-low-rank-test-vectors/README.md#01-proof]
referees: [attacks/auto-S42205-low-rank-test-vectors/referees.md#03-referee-s42135]
superseded_by:
tags: [reduction, rank-extent, fidelity, NORM-BASED]
lean:
statement_sha: 7c0fc831ef044e47
---

## Statement

If Conjecture EXT_gamma ([[S39565]]) holds with exponent $\gamma<\frac12$ and constant $C_E$, then Conjecture FLR ([[S42132]]) holds with exponent $\epsilon=\frac1{2\gamma'}-1>0$, where $\gamma'=\max(\gamma,\frac14)$, and with every constant $c\in(0,\theta)$, $\theta=\log_2(1/\cos^2\frac\pi8)$.

## Description

Proof (`01-proof.md`, Section 4). For a unit vector and any stabilizer decomposition $\phi=\sum_ic_is_i$, $1=\sum_ic_i\langle\phi|s_i\rangle\le\sqrt{F(\phi)}\sum_i|c_i|$, so $F(\phi)\ge1/\xi(\phi)$ with the extent $\xi=\Lambda_S^2$ of [[S2301]]. At rank at most $n^{2+\epsilon}$, EXT gives $\xi(\phi)\le2^{C_En^{\gamma'(2+\epsilon)}}$ and $\gamma'(2+\epsilon)=\gamma'+\frac12<1$, so $\log_2(1/F(\phi))=o(n)$. NORM-BASED.

## Evidence

`attacks/auto-S42205-low-rank-test-vectors/README.md#01-proof`.

## History

- 2026-12-02 created by agent C (PR 73).
- 2026-12-02 refereed Correct by a fresh referee (`03-referee-S42135.md`). Remarks: the step to the extent bound needs $C_E\ge0$, which follows from $\mathcal S_{\rm opt}(1)=1$; the normalisation of $\Lambda_S$ is the one of S2300(1).
