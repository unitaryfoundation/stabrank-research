---
id: S46823
aliases: [S46823]
kind: theorem
title: rank three is a bounded problem - every unit vector of stabilizer rank at most 3 with stabilizer fidelity at most 0.27 is Clifford equivalent to g tensor |0>^(n-64), and the rank-three fidelity floor mu_3 either equals 3/11 or is attained on a bounded number of qubits
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S43021-rank-three-fidelity
uses: [S46820, S46821, S46822, S43190]
related: [S43021, S46502]
proofs: [attacks/auto-S43021-rank-three-fidelity/README.md#01-agent-triples]
referees: [attacks/auto-S43021-rank-three-fidelity/referees.md#05-referee-s46823]
superseded_by:
tags: [fidelity, NORM-BASED]
lean:
statement_sha: 216c808d3ee4f43f
---

## Statement

Let $F$ be the stabilizer fidelity and $\mu_3$ the least value of $F$ over nonzero vectors of stabilizer rank at most 3 on any number of qubits, as in [[S46821]].
1. Every unit vector $f$ on $n\ge64$ qubits with $\chi(f)\le3$ and $F(f)\le0.27$ is Clifford equivalent to $g\otimes|0\rangle^{\otimes(n-64)}$ for some vector $g$ on 64 qubits.
2. Either $\mu_3=3/11$, or $\mu_3<3/11$ and some unit vector of stabilizer rank at most 3, on a bounded number of qubits, has $F=\mu_3$.

## Description

With [[S46821]] ($\mu_3\le3/11$) this turns the rank-three case of [[S43021]] into a finite question about block vectors in the normal form of [[S46820]]. The exact value of $\mu_3$ is still open: settling it needs exact fidelities of such block vectors on up to 64 qubits, which this run did not compute. The explicit uniform floor stays $1/22$ ([[S46502]]); this card does not improve the constant.

**Proof** (`01-agent-triples.md`, Theorem R3D and Corollary R3D').
- Rank at most 2 has $F\ge3/8$ ([[S43190]]). So take a minimal decomposition with three terms, labelled so that $d_{12}$ is the least pairwise distance.
- If $d_{12}\ge14$, [[S46822]] with singleton clusters gives $F\ge0.2815$.
- If $d_{12}\le13$ and $d_{13},d_{23}\ge50$, [[S46822]] with clusters $\{1,2\}$ and $\{3\}$ gives $F\ge\frac3{11}\cdot0.9939>0.271$, using the rank-2 floor $3/8$ for the pair.
- Otherwise, [[S46820]] (with base $s_1$ or $s_2$) puts the span on at most $13+49+2=64$ qubits.
- Part 2: for $\mu_3<3/11$, the same argument with larger separation puts every vector below $\frac12(\mu_3+\frac3{11})$ on a fixed number of qubits. There the rank-$\le3$ unit vectors form a compact set and $F$ is continuous.

## Evidence

Proof file above, with the constants computed.

## History

- 2026-12-07 proved by agent B (claim S43021, run 98b, PR 201, ids S46820-S46859); awaiting a referee.
- 2026-12-07 fresh-context referee `05-referee-S46823`: Correct. It checked that the cases are exhaustive and how PS is applied in both separated cases, recomputed $14161/50304=0.281509$ and $0.271066$, and checked the qubit count $64$ and the compactness argument. Required fixes:
  - make $3\epsilon_1<1$ and $\frac{11}3\epsilon_2<1$ standing hypotheses of Theorem R3D (applied in the proof file);
  - confirm the card states only Corollary R3D', restricted to $n\ge64$ (confirmed).

  Novelty: modest, new as far as the referee knows. Status refereed.
