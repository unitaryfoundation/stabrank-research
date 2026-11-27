---
id: S37883
aliases: [S37883]
kind: theorem
title: box decomposition - for m = 2n, n coprime to 30, W_m^(x)3 is a sum of (m/2)^3 product stabilizer states in which every Pauli with two X-ones in one block fixes at most m/2 terms
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37746, S37881, S37884, S37742, S37703]
proofs: [attacks/round57-layer-three/07-referee-03.md]
referees: []
superseded_by:
tags: [third-layer, W-state, product, upper-bound, Pauli-projection, structure]
lean:
statement_sha: 577857ad88d1bacc
---

## Statement

Let $n\ge7$ be an integer with $\gcd(n,30)=1$ and $m=2n$. Index each of three disjoint blocks $A,B,C$ of $m$ qubits by $\{0,1\}\times\mathbb Z_n$, and for two distinct qubits $x,x'$ of a block let $p_{\{x,x'\}}=|e_x\rangle+|e_{x'}\rangle$ (the state $|01\rangle+|10\rangle$ on $x,x'$ and $|0\rangle$ on the other qubits of the block). For $(i,j,k)\in\mathbb Z_n^3$ put
$$t_{ijk}=p_{\{(0,i),(1,i+2j+2k)\}}\otimes p_{\{(0,j),(1,j+2i+2k)\}}\otimes p_{\{(0,k),(1,k+2i+2j)\}}.$$
Then $\sum_{(i,j,k)\in\mathbb Z_n^3}t_{ijk}=W_m\otimes W_m\otimes W_m$, the $n^3=(m/2)^3$ states $t_{ijk}$ are pairwise distinct stabilizer states, and every Hermitian Pauli operator $Q$ whose $X$-part has at least two ones in one of $A,B,C$ satisfies $|\{(i,j,k):Qt_{ijk}=t_{ijk}\}|\le n$. In particular, if $\chi(W_m^{\otimes3})=(m/2)^3$, then $W_m^{\otimes3}$ has an optimal decomposition in which every such $Q$ fixes at most $m/2$ terms.

## Description

A partition of the grid $[m]^3$ into $2\times2\times2$ combinatorial boxes $P_A\times P_B\times P_C$ in which each pair of each block occurs in only $n$ boxes; the product decomposition (fixed pairings) has each pair in $n^2$ boxes. Same number of terms as the product decomposition.

Proof. $t_{ijk}$ is the sum of the 8 basis vectors $e_x\otimes e_y\otimes e_z$ of its box. A grid point $((\alpha,x),(\beta,y),(\gamma,z))$ lies in box $(i,j,k)$ iff a linear system over $\mathbb Z_n$ holds with rows $(1,0,0)$ or $(1,2,2)$ (as $\alpha=0$ or $1$), $(0,1,0)$ or $(2,1,2)$, $(0,0,1)$ or $(2,2,1)$. The determinant is $1$ with at most one row of the second kind, $-3$ with two, $5$ with three; all are units since $\gcd(n,30)=1$, so the boxes partition the $8n^3$ points and the sum is $W_m^{\otimes3}$. For $Q=\pm Q_A\otimes Q_B\otimes Q_C$ and $t=p\otimes q\otimes r$, $Qt=t$ forces $Q_Ap\propto p$; $Q_A$ sends $e_y$ to a multiple of $e_{y+v_A}$, so the $A$-part $v_A$ of the $X$-part is $0$ or $e_x+e_{x'}$ for the pair $\{x,x'\}$ of $p$. If $v_A$ has two ones it determines the $A$-pair $\{(0,i),(1,i')\}$, and the boxes with that pair have $i$ fixed and $2(j+k)=i'-i$: $n$ of them ($2$ is a unit). Same for $B$, $C$. $X_xX_{x'}$ attains $n$.

Consequences. (1) [[S37746]] (SH$(\theta)$, universal over optimal decompositions) with $\theta>1$ forces $\chi(W_m^{\otimes3})<(m/2)^3$ at these $m$ ([[S37884]]); the existential form [[S37881]] does not. (2) Optimality of a decomposition is no reason for heavy factor sharing: at the product size, sharing can be spread to $m/2$ terms per pair. Any argument for SH-type sharing must use more than the count $|T|=\chi$, e.g. choose the decomposition. (3) Nothing here bears on whether $(m/2)^3$ is optimal.

## Evidence

`attacks/round57-layer-three/07-referee-03.md` §1.5 (Box decomposition, proof, determinants).

## History

- 2026-11-23 created in round 57 by referee 07 (of line 03).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
