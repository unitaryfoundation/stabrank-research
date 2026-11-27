---
id: S37852
aliases: [S37852]
kind: proposition
title: move kill bound - a stabilizer move removing r coordinates of the W block kills at most chi(phi_c) - chi(phi_(c-r)) <= ceil(r/2) gamma(m,m) terms of an optimal decomposition; so SM(eps) forces gamma(m,m) >= m^(1+eps), and S37703 fails if product decompositions are optimal
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37703, S37850, S37851, S37702, S35821, S35511, S37385]
proofs: [attacks/round57-layer-three/06-referee-02b.md]
referees: []
superseded_by:
tags: [W-state, product, Pauli-projection, move, increment-law, third-layer, barrier]
lean:
statement_sha: 432629371e9b57d9
---

## Statement

Let $\gamma(m,m)=\chi(W_m\otimes W_m)$, $\phi_c=W_m\otimes W_m\otimes W_c$ and $K_c=\chi(\phi_c)$.
(a) Let $T$ be a set of $K_c$ stabilizer states with $\phi_c\in\operatorname{span}T$, and $M$ a composition of operators $\frac12(I-\lambda Q)$ ($Q$ a Hermitian Pauli operator, $\lambda=\pm1$) and $r$ single-qubit contractions, $1\le r\le c-1$, with $M\phi_c=\kappa\phi_{c-r}$, $\kappa\ne0$, after a bijection of the uncontracted qubits onto those of $\phi_{c-r}$. Then $|\{t\in T:Mt=0\}|\le K_c-K_{c-r}\le\lceil r/2\rceil\,\gamma(m,m)$.
(b) If S37703 or S37850 holds with constant $\epsilon$, then $\gamma(m,m)\ge m^{1+\epsilon}$ for all large $m$.
(c) Suppose $K_c=\lceil c/2\rceil\gamma(m,m)$ for all $1\le c\le m$ and all $m$. Let $m\equiv1$ or $2\pmod4$ and let $c_*$ be the least integer with $c_*\ge\frac m2+1$. Then $c_*$ is even, every integer $r$ with $1\le r\le c_*-\frac m2$ equals $1$, and every map $M$ as in (a) with $r=1$ kills no element of any optimal $T$ for $\phi_{c_*}$. Hence under this supposition S37703 is false.

## Description

(a) The first inequality is the move lemma of S37703/S37704 read backwards: the nonzero images $Mt$ are multiples of stabilizer states spanning a space containing $\phi_{c-r}$, so at least $K_{c-r}$ of them are nonzero. The second comes from $W_c=W_{c-1}\otimes|0\rangle+|0^{c-1}\rangle\otimes|1\rangle$ and $W_c=W_{c-2}\otimes|00\rangle+|0^{c-2}\rangle\otimes(|01\rangle+|10\rangle)$, which give $K_c\le K_{c-1}+\gamma(m,m)$ and $K_c\le K_{c-2}+\gamma(m,m)$.
(b) At $c=m$ the move of SM gives $rm^{1+\epsilon}\le\lceil r/2\rceil\gamma(m,m)$ and $r\ge\lceil r/2\rceil$. So SM with $\epsilon<\frac15$ is consistent with S37385, and with $\epsilon\ge\frac15$ it would also raise the second layer.
(c) $c_*=\frac m2+1$ for even $m$ and $\frac{m+3}2$ for odd $m$; both are even exactly when $m\equiv1,2\pmod4$, and $c_*-\frac m2\in\{1,\frac32\}$. The supposition (product decompositions optimal, the layer-3 analog of S0339 that S37703 cites as evidence) gives $K_{c_*}=K_{c_*-1}$, and (a) gives zero kills. So the sentence of S37703 "SM holds with every $\epsilon<\frac15$ wherever product decompositions are optimal" is false, and S37703 should be read through S37850 (range $c\ge\frac m2+2$, where $r=2$ is always allowed and the evidence is valid). For $m\equiv0,3\pmod4$, $c_*$ is odd and the singleton term of the pair decomposition gives a one-coordinate move killing $\gamma(m,m)$ terms.

The same parity phenomenon is the reason single-coordinate product increments vanish (S37702): moves must be allowed two coordinates.

## Evidence

`attacks/round57-layer-three/06-referee-02b.md`, Section 1.4.

## History

- 2026-11-23 created in round 57 by referee 06 (referee B of line 02).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
