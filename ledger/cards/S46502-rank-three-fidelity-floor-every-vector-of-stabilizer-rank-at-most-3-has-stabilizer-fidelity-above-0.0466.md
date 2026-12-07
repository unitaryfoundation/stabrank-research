---
id: S46502
aliases: [S46502]
kind: theorem
title: rank-three fidelity floor - every unit vector of stabilizer rank at most 3, on any number of qubits, has stabilizer fidelity above 0.0466 > 1/22
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43106-one-witness
uses: [S43190, S44620, S45420, S0040, S0001]
related: [S43106, S43021, S2305, S44860]
proofs: [attacks/auto-S43106-one-witness/README.md#01-agent-witness]
referees: [attacks/auto-S43106-one-witness/referees.md#04-referee-s46502]
superseded_by:
tags: [fidelity, NORM-BASED]
lean:
statement_sha: 5965f2881ee2fadd
---

## Statement

Every unit vector $v\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, with stabilizer rank $\chi(v)\le3$ has stabilizer fidelity $F(v)=\max_s|\langle s|v\rangle|^2>0.0466$, the maximum over stabilizer states $s$.

## Description

The uniform floor at rank 3. Before this, the best floor that holds for every $n$ came from the rank-extent bound S2305 and was about $2^{-33.4}$. It is not sharp: the 5-qubit search recorded on [[S43021]] found least aligned fidelity about $0.349$. Rank 2 has the exact floor $3/8$ ([[S43190]]).

**Proof** (`README.md#01-agent-witness`, Theorem R3; NORM-BASED).
- *Setup.* Rank at most 2 is [[S43190]]. At rank 3 a minimal decomposition has independent terms. Their overlaps are $0$ or $2^{-d_{ij}/2}$, with $d_{ij}$ the Lagrangian distance ([[S44620]](1)).
- *Close graph connected.* Join two terms when $d_{ij}\le3$. If this graph is connected, some term is within distance 3 of both others. Expanding all three terms in that term's eigenbasis gives a support of at most $1+8+8$ states: this is the coefficient lemma in the proof of [[S45420]]. So $F\ge1/17$.
- *Otherwise.* Some term is at distance at least 4 from both others. The off-diagonal part $H_0$ of the Gram matrix has characteristic polynomial $t^3-pt-q$ with $p\le0.625$ and $|q|\le0.0884$. So both $H_0$ and $-H_0$ have largest eigenvalue below $0.86$, and $\lambda_{\min}(G)>0.14$. Then $F\ge\lambda_{\min}(G)/3>0.0466$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S43106, run 92, PR 193).
- 2026-12-07 refereed by a fresh-context referee (`04-referee-S46502.md`): Correct. The referee recomputed every constant and checked that the cases are exhaustive. Fixes, applied in the proof file and `uses`:
  - the disconnected case bounds $|q|$, and the same computation applies to $-H_0$;
  - cite [[S44620]] and the coefficient lemma of [[S45420]].

  Status refereed.
