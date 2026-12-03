---
id: S45584
aliases: [S45584]
kind: theorem
title: reduction - BWX_poly (S45581) with constants (A, C1, C2) implies polynomial rank-extent S_opt(k) <= A 4^(1+C1) (9/2)^C2 k^(1+2 C1+C2), hence S42120
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S45580-bwx-quasi-polynomial
uses: [S45582]
assumes: [S45581]
concludes: [S42120]
related: [S45100, S45103, S41800]
proofs: [attacks/auto-S45580-bwx-quasi-polynomial/README.md#02-corollaries]
referees: [attacks/auto-S45580-bwx-quasi-polynomial/referees.md#05-referee-s45584]
superseded_by:
tags: [reduction, rank-extent, lattice]
lean:
statement_sha: e54d9428df1ecc0e
---

## Statement

If [[S45581]] (BWX_poly) holds with constants $(A,C_1,C_2)$, then $\mathcal S_{\rm opt}(k)\le A\,4^{1+C_1}(9/2)^{C_2}\,k^{1+2C_1+C_2}$ for every $k\ge1$; in particular [[S42120]] holds.

## Description

**Proof** (`02-corollaries.md`, Proposition 2). The transfer lemma [[S45582]] with $\Phi(n,N)=A(n+1)^{C_1}N^{C_2}$, evaluated at $n=m(k)$ with $m(k)+1\le4k^2$ and $N=9k/2$.

**Compared with [[S45103]].** S45103 assumes BWX ([[S45100]]), the case $C_1=0$, and gets degree $C-1$ without the qubit reduction. The degree here is larger, but the bound may grow polynomially in $n$.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45580, PR 170, run 55).
- 2026-12-03 refereed by a fresh-context referee (`05-referee-S45584.md`): Correct. The referee checked BWX_poly in the form of `02-corollaries.md` ($A\ge1$, $C_1,C_2\ge0$, all $n\ge1$); the prover confirmed this is the sealed Statement of [[S45581]]. Status refereed.
