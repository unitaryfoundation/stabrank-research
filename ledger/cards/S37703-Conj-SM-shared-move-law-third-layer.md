---
id: S37703
aliases: [S37703]
kind: conjecture
title: Conj SM - shared-move law - some optimal decomposition of W_m x W_m x W_c admits one stabilizer move removing r coordinates of the block C and killing at least r m^(1+eps) terms
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37704, S37700, S37701, S37702, S35821, S33421, S33306, S0339, S0622]
proofs: []
referees: []
superseded_by: S37850
tags: [W-state, product, Pauli-projection, move, shared-factor, third-layer, open]
lean:
statement_sha: 9d529983bc0bf2e6
---

## Statement

There is $\epsilon>0$ such that for all large $m$ and every integer $c$ with $\frac m2+1\le c\le m$ the following holds. Let $\phi_c=W_m\otimes W_m\otimes W_c$ on blocks $A,B,C$. Some optimal decomposition $T$ of $\phi_c$ (a set of $\chi(\phi_c)$ stabilizer states spanning a space containing $\phi_c$) admits a linear map $M$, a composition of operators $\frac12(I-\lambda Q)$ ($Q$ a Hermitian Pauli operator, $\lambda=\pm1$) and single-qubit contractions $\langle b|_i$ ($b\in\{0,1\}$), together with an integer $r$, $1\le r\le c-\frac m2$, such that $M\phi_c=\kappa\,\phi_{c-r}$ for some $\kappa\ne0$ (after an identification of the uncontracted qubits with $A$, $B$ and a block of $c-r$ qubits), and $|\{t\in T:Mt=0\}|\ge r\,m^{1+\epsilon}$.

## Description

The structural statement behind every move-type increment law at layer 3. The move lemma ($|T|\ge|\{t:Mt=0\}|+\chi(\phi_{c-r})$, because $M$ maps stabilizer states to stabilizer states or $0$) turns SM into $\chi(W_m^{\otimes3})\ge(\frac m2-1)m^{1+\epsilon}$ and S0622 at $k=3$ (S37704). Moves include zero restrictions $\langle0_S|$, the R5 move $\langle00|_{ij}\frac12(I-\lambda Q)$ with two $X$-ones of $Q$ at $i,j\in C$ (S35821), and $\langle00|_{ij}\frac12(I+Z_iZ_j)$.

Restatement check: no size hypothesis on $T$; a lower bound on $\chi(\phi_c)$ does not produce a move, so SM is not vacuously true; it is sufficient for, not equivalent to, S0622 or IIL3 (S33421). Evidence for: in a product decomposition $S\otimes E$ ($S$ optimal for $W_m\otimes W_m$, $E$ the pair decomposition of $W_c$) the R5 move at a pair $\{j,j'\}$ of $E$ with $Q=X_jX_{j'}$ kills all $\chi(W_m\otimes W_m)\ge m^{6/5-o(1)}$ terms carrying that pair (S37385), so SM holds with every $\epsilon<\frac15$ wherever product decompositions are optimal (the layer-3 analog of S0339). Why present tools do not give it: the cheap clusters of S37384 certify at most $\dim\pi_C\le c$ fixed terms per Pauli (S37700, ceiling $n^{4/3}$), and zero restrictions kill only terms serving few slices (S37702); SM needs forced sharing of one Pauli (or one restriction pattern) by $m^{1+\epsilon}$ terms. Relative form: gain $\ge\epsilon r\chi(W_m\otimes W_m)$ per move gives the product form of IIL3, $\chi(W_m^{\otimes3})\ge\epsilon(\frac m2-1)\chi(W_m\otimes W_m)$, exponent $\frac{11}5$ with S37385. An averaged version (gain rate $m^{1+\epsilon}$ on a positive fraction of the coordinates of the descent) also suffices.

## Evidence

`attacks/round57-layer-three/02-increment-law.md`, Section 1.4 and Section 2 (the high-service profile that SM excludes).

## History

- 2026-11-23 created in round 57 by line 02 (increment law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S37850 (referee).
