---
id: S37850
aliases: [S37850]
kind: conjecture
title: Conj SM' - shared-move law with corrected range (corrects S37703) - for m/2 + 2 <= c <= m some optimal decomposition of W_m x W_m x W_c admits one stabilizer move removing r <= c - m/2 coordinates and killing at least r m^(1+eps) terms
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37703, S37851, S37852, S37700, S37701, S37702, S35821, S33421, S0339, S0622]
proofs: []
referees: []
superseded_by:
tags: [W-state, product, Pauli-projection, move, shared-factor, third-layer, open]
lean:
statement_sha: aa9d5516dc7c061a
---

## Statement

There is $\epsilon>0$ such that for all large $m$ and every integer $c$ with $\frac m2+2\le c\le m$ the following holds. Let $\phi_c=W_m\otimes W_m\otimes W_c$ on blocks $A,B,C$ of sizes $m,m,c$. Some set $T$ of $\chi(\phi_c)$ stabilizer states with $\phi_c\in\operatorname{span}T$ admits an integer $r$ with $1\le r\le c-\frac m2$ and a linear map $M$, a composition of operators $\frac12(I-\lambda Q)$ ($Q$ a Hermitian Pauli operator, $\lambda=\pm1$) and exactly $r$ single-qubit contractions $\langle b|_i$ ($b\in\{0,1\}$), such that for some bijection of the $2m+c-r$ uncontracted qubits onto the qubits of $\phi_{c-r}$ (blocks of sizes $m,m,c-r$) one has $M\phi_c=\kappa\,\phi_{c-r}$ with $\kappa\ne0$, and $|\{t\in T:Mt=0\}|\ge r\,m^{1+\epsilon}$.

## Description

Corrected form of S37703, whose range $\frac m2+1\le c\le m$ forces a one-coordinate move ($r=1$) at the least admissible $c$, which is even when $m\equiv1,2\pmod4$; at even $c$ product optimality gives $\chi(\phi_c)=\chi(\phi_{c-1})$, so no one-coordinate move kills anything (S37852(c)). Starting at $c\ge\frac m2+2$ always allows $r=2$. SM' is implied by S37703 (fewer values of $c$) and still gives S0622 (S37851).

Evidence for: if product decompositions $S\otimes E$ are optimal ($S$ optimal for $W_m\otimes W_m$, $E$ the pair decomposition of $W_c$), then at odd $c$ the contraction $\langle0|_j$ at the singleton $|e_j\rangle$ of $E$ ($r=1$) kills the $\gamma(m,m)$ terms $s\otimes|e_j\rangle$, and at even $c\ge\frac m2+2$ the R5 move $\langle00|_{jj'}\frac12(I-X_jX_{j'})$ ($r=2$, image $\frac12\phi_{c-2}$, S35821) kills the $\gamma(m,m)$ terms $s\otimes(|e_j\rangle+|e_{j'}\rangle)$; $\gamma(m,m)\ge m^{6/5-o(1)}$ (S37385) exceeds $2m^{1+\epsilon}$ for every $\epsilon<\frac15$ and large $m$.

Necessary consequences (S37852): every move with $r$ contractions kills at most $\chi(\phi_c)-\chi(\phi_{c-r})\le\lceil r/2\rceil\gamma(m,m)$ terms of an optimal decomposition, so SM'($\epsilon$) implies $\gamma(m,m)\ge m^{1+\epsilon}$; for $\epsilon<\frac15$ this is known, for $\epsilon\ge\frac15$ SM' would also improve the second layer.

Restatement check: no size hypothesis on $T$; the move lemma is one-directional, so no lower bound on $\chi(\phi_c)$ (superquadratic or not) yields a move; not implied by S0622, S0351 or IIL3 (S33421) as far as known. Why present tools do not give it: Lemma P / Theorem CC certify at most $\dim\pi_C(V_u)-1\le c-1$ fixed terms per Pauli and descents with those certificates gain $O(c^{4/3})$ (S37853); zero restrictions of $r$ coordinates kill only terms serving at most $r$ slices (S37702). SM' needs forced sharing of one Pauli or restriction pattern by $m^{1+\epsilon}$ terms. Relative form (gain $\ge\epsilon r\gamma(m,m)$ per move) gives $\chi(W_m^{\otimes3})\ge\epsilon(\frac m2-2)\gamma(m,m)$, exponent $\frac{11}5$ with S37385.

## Evidence

`attacks/round57-layer-three/06-referee-02b.md`, Section 1.4; original statement and evidence in `attacks/round57-layer-three/02-increment-law.md`, Section 1.4.

## History

- 2026-11-23 created in round 57 by referee 06 (referee B of line 02) as the corrected form of S37703 (S37703 should get `superseded_by: S37850`).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
