---
id: S41201
aliases: [S41201]
kind: theorem
title: fidelity-driven mod-r vector-valued point-rank - unconditional full quadratic MVPR(2) when L_Psi >= d for all r >= 0 (NORM-BASED)
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0040, S2300, S41200]
assumes: []
concludes: []
related: [S2305, S39060, S40920, S40926, S41081, S41202, S41203]
proofs: [attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md]
referees: [attacks/round62-dicke-beyond-32-25/24-referee-21.md]
superseded_by:
tags: [point-rank, fidelity, extent, entangled-terms, lower-bound, quadratic, NORM-BASED, round62]
lean:
statement_sha: 4434041f81f0d01f
---

## Statement

Let $F,R$ be disjoint finite qubit sets ($|F|=w\ge d\ge 1$, $|R|=n_R\ge 0$), $r\ge 0$ an integer, $\Psi\in\mathbb C^{\mathbb F_2^{n_R}}$ a nonzero vector with fidelity deficit $L_\Psi:=\log_2(1/F_S(\Psi))>0$ ([[S0040]]), and suppose
$$|0^w\rangle_F\otimes|\Psi\rangle_R\ =\ \sum_{j=1}^r a_j\,|s_j\rangle\ +\ \sum_{t\in S_F}c_t\,|t\rangle$$
by (arbitrarily entangled) stabilizer states $s_1,\dots,s_r$ and $t\in S_F$ satisfying $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for every $t\in S_F$. Put $K:=r+|S_F|\ge 2$ and $m:=\min(d,L_\Psi)>0$. Then:
- (a) (Unconditional for all $r\ge 0$; full quadratic `MVPR(2)` whenever $L_\Psi\ge d$.)
  $$r+|S_F|\ \ge\ \frac{m^2}{128\log_2\big(2(r+|S_F|)\big)},\qquad\text{and whenever }m\ge 1,\qquad r+|S_F|\ \ge\ \frac{m^2}{256\log_2(2m)}.$$
  In particular, whenever $L_\Psi\ge d\ge 1$, one has $r+|S_F|\ge\frac{d^2}{256\log_2(2d)}$ unconditionally for every $r\ge 0$, with no dimension-gap or entanglement hypothesis.
- (b) (Asymmetric regime $L_\Psi\le d$.) Whenever $16\log_2(2K)\le L_\Psi\le d$ and $r\le\frac{L_\Psi^2}{64\log_2(2K)}$,
  $$r+|S_F|\ \ge\ \frac{d\cdot L_\Psi}{128\log_2(2K)}.$$

## Description

Unconditional resolution of Conjecture `MVPR(2)` ([[S40926]]) across the entire high-fidelity-deficit regime $L_\Psi=\log_2(1/F_S(\Psi))\ge d$, for arbitrary $r\ge 0$ and arbitrary entanglement, plus the sharp asymmetric bound $\Omega(d L_\Psi/\log K)$ when $L_\Psi\le d$ and $r\le L_\Psi^2/(64\log_2(2K))$.

Proof idea: by [[S41200]] and extent–fidelity duality ($|\langle\alpha|\Psi\rangle|^2\le\Lambda_S(|\alpha\rangle)^2 F_S(\Psi)\|\Psi\|_2^2$), no integer $q_0\in[2,K]$ can satisfy both $(4q_0-6)\ell+2K/q_0+2\le d$ (forcing $\|\beta\|_2\le\frac12\|\Psi\|_2$, hence $|\langle\alpha|\Psi\rangle|\ge\frac12\|\Psi\|_2^2$) and $(4q_0-6)\ell+r/q_0+3<L_\Psi$ (where $\ell=\log_2(2K)$). In (a), choosing $q_0=2$ for $2\le K\le 7$ and $q_0=\min(K,\lfloor m/(8\ell)\rfloor)$ for $K\ge 8$ contradicts $K<m^2/(128\ell)$; in (b), choosing $q_0=\min(K,\lfloor L_\Psi/(8\ell)\rfloor)$ contradicts $K<d L_\Psi/(128\ell)$. NORM-BASED via [[S41200]] / [[S2300]] / fidelity duality. Feeds directly into [[S41203]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md`, Section 1.2 (Theorem 1.2).

## History

- 2026-11-25 created in round 62 by line 21 (wave 4).
