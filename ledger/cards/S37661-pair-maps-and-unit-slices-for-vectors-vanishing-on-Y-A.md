---
id: S37661
aliases: [S37661]
kind: lemma
title: pair maps and unit slices for any vector vanishing where a block has weight at least 2 - R5 move and slice count for W_a tensor Phi
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35821, S36372, S0373, S37662]
proofs: [attacks/round57-layer-three/01-product-law.md]
referees: [attacks/round57-layer-three/08-referee-01.md]
superseded_by:
tags: [W-state, product, Pauli-projection, slice, third-layer]
lean:
statement_sha: 35bbe8af3ca26568
---

## Statement

Let $A$ be a set of qubits, $\phi$ a vector on $N_q\ge|A|$ qubits with $\phi(x)=0$ whenever $|x_A|\ge2$, and $T$ a finite set of stabilizer states with $\phi\in\mathrm{span}\,T$. For a stabilizer state $t$ let $A_t=a_t+V_t$ be its support and $\pi_t=\dim\pi_A(V_t)$.
(a) Let $p=\{i,j\}\subseteq A$, and let $M=\langle00|_p$ or $M=\langle00|_p\circ\frac12(I-\lambda Q)$ with $\lambda=\pm1$ and $Q$ a Hermitian Pauli operator whose $X$-part contains $i$ and $j$. Then $M\phi$ is a nonzero multiple of $\langle00|_p\phi$ (or both are $0$), and $|T|\ge|\{t\in T:Mt=0\}|+\chi(\langle00|_p\phi)$.
(b) $\sum_{t\in T}(\pi_t+1)\ge\sum_{i\in A}\chi(\langle e_i|_A\phi)$, where $\langle e_i|_A$ sets the qubits of $A$ to the weight-one string $e_i$.
For $\phi=W_a\otimes\Phi$ ($|A|=a$, $\Phi\ne0$ on the other qubits): $\langle00|_p\phi=W_{a-2}\otimes\Phi$ and $\langle e_i|_A\phi=\Phi$.

## Description

(a) is the R5 move [[S35821]] with the second factor $W_b$ replaced by anything: $Q$ shifts by its $X$-part $v$, and for $x_i=x_j=0$ the point $x+v$ has weight $\ge2$ on $A$, so $\langle00|_pQ\phi=0$; terms fixed by $\lambda Q$ (and terms whose $A$-support avoids $x_p=00$, for the plain restriction) are annihilated, the others go to multiples of stabilizer states. (b) is the projected block reach of round 56 (S36372 form) for any $\phi$: a flat of dimension $\pi_t$ contains at most $\pi_t+1$ of the affinely independent unit vectors. A term with $A$-support $\{0,e_i\}$ is annihilated by no pair map. Used by [[S37662]] (descent for $W_a\otimes\Phi$).

## Evidence

`attacks/round57-layer-three/01-product-law.md`, Section 1.1 (Lemma 1).

## History

- 2026-11-23 created in round 57 by line 01 (product law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/08-referee-01.md (fixes listed there).
