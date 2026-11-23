---
id: S35346
aliases: [S35346]
kind: theorem
title: weight-one layer exact - chi(g) >= ceil(|supp g|/2) for every vector on weights <= 1 with arbitrary coefficients; S_1(K) = T_1(K) = 2K and N_1(K) = 4K
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0030, S0031, S35340, S35341]
assumes: []
concludes: []
related: [S35342, S35345]
proofs: [attacks/round53-pg/04-layer-ladder.md, writeup/wstate/main.tex]
referees: []
superseded_by: S33171
tags: [W-state, support-rank, ladder, lower-bound, exact-values]
lean:
statement_sha: 464b3c521452ae66
---

## Statement

Let $h=c_0|0^n\rangle+\sum_{i\in A}a_i|e_i\rangle$ with $a_i\ne0$ for $i\in A$ and $c_0\in\mathbb C$ arbitrary. Then $\chi(h)\ge\lceil|A|/2\rceil$, with equality for $W_m$. Consequently, with [[S35340]], $S_1(K)=T_1(K)=2K$ and $N_1(K)=4K$ for all $K\ge1$.

## Description

The base rung of the ladder ($\beta_1=1$): the stabilizer rank of a weight-one vector is at least half its support, whatever the coefficients. The weighted form is Equation (W-weighted) of the W paper and is proved in Lean (`w_weighted_lower`); [[S0030]] states only $W_n$. Proof: [[S35342]] at $k=1$, i.e. projection-separation ([[S0031]]): a killed term costs at most two weight-one points, because fixing to $0$ one coordinate (if the Pauli's $X$-part has weight $1$) or two coordinates of it (otherwise) returns a vector of the same form. The argument only tracks which points are nonzero, never divides by a coefficient. $N_1(K)\le S_1(2K)=4K$ by [[S35341]]; equality from $K$ disjoint $4$-qubit blocks, each carrying the uniform superposition of its odd-weight strings (weights $1,3$ only, so the sum vanishes on $\Lambda_5\cup\Lambda_9\cup\cdots$). So the factor $2$ of the support form is attained at layer 1.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.5 (Theorem 1.8, Proposition 1.9); `writeup/wstate/main.tex` (weighted W); `lean/Dicke/W/Lower.lean`.

## History

- 2026-11-22 created in round 53 by line 04. Coordinator: check whether the weighted W bound already has a card (it may live only inside the proof of S0030); if so, keep only the $S_1$, $N_1$ consequences here.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S33171 (referee).
