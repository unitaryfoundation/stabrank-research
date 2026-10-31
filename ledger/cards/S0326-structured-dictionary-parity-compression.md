---
id: S0326
aliases: [S0326]
kind: lemma
title: structured dictionary: rank of psi_{a,b} over the (odd, odd) stabilizer states equals gamma(a,b); parity compression onto the full dictionary on a + b - 2 qubits
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0316]
related: []
proofs: [writeup/series/06i_w_products_exact_cells.tex, attacks/dicke-program/proofs/structured_rank/structured_rank.tex]
referees: [attacks/round36-referee/referee-N70.md]
superseded_by:
tags: [W-state, structure, symmetry]
statement_sha: 1b0e46e5ff669d0d
---

## Statement

Let $\mathcal D(a,b)$ be the set of stabilizer states $s$ on $a+b$ qubits with $Z_Ls=-s$ and $Z_Rs=-s$. (1) Every term of every optimal decomposition of $\psi_{a,b}$ lies in $\mathcal D(a,b)$, the rank of $\psi_{a,b}$ over $\mathcal D(a,b)$ equals $\gamma(a,b)$, and the optimal decompositions of $\psi_{a,b}$ are exactly its optimal decompositions over $\mathcal D(a,b)$; optimality cannot be weakened to minimality. (2) With $U=U_a\otimes U_b$ the CNOT circuit collecting the parity of each side on its first qubit, there is a linear bijection $\Gamma$ from the vectors supported on bidegree (odd, odd) onto all vectors on the $a+b-2$ remaining qubits, $U\phi=|1\rangle\otimes|1\rangle\otimes\Gamma(\phi)$, with $\Gamma(\psi_{a,b})=g_{a-1}\otimes g_{b-1}$ where $g_m=\mathbf 1\{y\in\mathbb F_2^m:|y|\le1\}$; $\Gamma$ restricts to a bijection up to scalars from $\mathcal D(a,b)$ onto all stabilizer states on $a+b-2$ qubits, so $|\mathcal D(a,b)|=N_{a+b-2}$, and it maps decompositions of $\psi_{a,b}$ over $\mathcal D(a,b)$ bijectively onto decompositions of $g_{a-1}\otimes g_{b-1}$, preserving term count, coefficients, and minimality. Hence $\gamma(a,b)=\chi(g_{a-1}\otimes g_{b-1})$.

## Description

Note 6i, Lemma 2 and Proposition 3. (1) is [[S0316]] plus linear independence of the terms. (2) says what the symmetry pruning is worth: the dictionary shrinks by a factor $4(2^{n-1}+1)(2^n+1)$, and the pruned dictionary is the full dictionary two qubits down, which is exactly the dictionary over which [[S0322]] to [[S0325]] compute; the Clifford symmetries beyond the Paulis permute optimal decompositions without fixing terms, so no further pruning of individual terms is available. The cost of an exact computation at a cell is set by the enumeration of decompositions, not by the dictionary size.

## Evidence

`writeup/series/06i_w_products_exact_cells.tex` (Lemma 2, Proposition 3, Remark 4); source `attacks/dicke-program/proofs/structured_rank/structured_rank.tex`, `attacks/dicke-program/proofs/structured_rank/DESIGN.md`.

## History

- 2026-10-02 card created from Note 6i of the Dicke series.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N70.md`): Correct. S0316's proof re-read and sound; parity-class restriction gives (1); the minimal $\gamma+1$ example checks; $\Gamma$ is Clifford bookkeeping. $N_m$ is unnamed in the seal but defined in the pointer. |
