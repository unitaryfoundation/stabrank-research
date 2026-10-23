---
id: S0588
aliases: [S0588]
kind: question
title: Q - is e_min(t_2 tensor t_2) = 4 for n0 >= 7, i.e. is A_01(4) >= 4?
status: deprecated
priority: high
date: 2026-10-06
round: attacks/round28-amax
uses: [S0100, S0125, S0182, S0581, S0585]
related: [S0386, S0421, S0426, S0373, S0583, S0586]
proofs: [attacks/round29-depth/22-A01-four.md]
referees: []
superseded_by: S1040
tags: [question, exchange, 0/1-target, sieve, tensor]
statement_sha: 5c1e9a77f2f33905
---

## Statement

For $n_0\ge7$ the $0/1$ target $T=t_2^{(n_0)}\otimes t_2^{(n_0)}$, $t_2=\mathbf 1_{\{|x|\equiv1\ (4)\}}$, has $\chi(T)=4$ ([[S0581]]), $e^{\min}(t_2^{(n_0)})=2$ ([[S0182]]) and a rank-attaining span of depth $4$ ([[S0125]]). Is $e^{\min}(T)=4$, i.e. does every rank-attaining span of $T$ have depth $\ge4$? A positive answer gives $A_{01}(4)\ge4$ ([[S0585]]), hence $A_{01}(4)=A(4)$ if $A(4)=4$; a negative answer exhibits a shallow non-product optimal span of a tensor square whose factors have only deep optimal spans.

## Description

The first value of $M$ at which $A_{01}(M)<A(M)$ is possible is $M=4$ ($A_{01}(2)=A(2)=A_{01}(3)=A(3)=2$, [[S0584]]). By the slice lemma [[S0373]](4) applied along the chain $t_2^{(n_0)}\to t_2^{(n_0-1)}\to\dots\to u$ in each factor (all slices keep $\chi=4$), every 4-term decomposition of $T$ is an iterated Pauli lift of a 4-term decomposition of $u'\otimes u$ on 5 qubits, whose 4-term decompositions in turn restrict to decompositions of $u'\otimes u'$ with three nonzero slices (the two decompositions of [[S0583]] plus a fourth piece supported on the $|1\rangle$ slice), four nonzero dependent slices, or four independent slices (a $4$-dimensional stabilizer span containing $u'\otimes u'$ on 4 qubits). The complete list of those 4-dimensional spans is the computational bottleneck (about $3\cdot10^7$ exact quotient passes over the 36720 rays, of the order of $10^2$ core-hours in C unless the search is reorganised or pruned); the lifts and the lattice depths of the resulting 14-qubit spans are then finite and cheap. Lower bounds via lossless restriction ([[S0586]]) do not help: $u'\otimes u$ has $e^{\min}=0$. For $n_0\le6$ the answer is no ($e^{\min}=0$ via products of depth-0 decompositions).

## Evidence

`attacks/round28-amax/03-target-relative.md` §3 Remark (b), §4.

## History

- 2026-10-06 created in round 28 route 03.
- 2026-10-10 answered yes by round 29 route 22 ([[S1040]], refereed by route 49): e_min(t_2 tensor t_2) = 4 for n0 >= 7 and A_01(4) >= 4 ([[S1041]]); status deprecated with superseded_by S1040.
