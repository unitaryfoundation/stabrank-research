---
id: S38641
aliases: [S38641]
kind: lemma
title: Parity projection and restriction to sub-blocks - chi(W_l tensor Psi) is nondecreasing in l, a stall at block size m restricts to a stall at every l, and growth under a fixed-size W_l block implies TG-prime
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38190, S38251, S38290, S37700]
proofs: [attacks/round59-bk-star/02-entangled-regime.md]
referees: []
superseded_by: S38850
tags: [W-tower, restriction, parity, hereditary, stall]
lean:
statement_sha: d1f54c0e6c045087
---

## Statement

Let $\Psi\ne0$ on $R$, $C$ a block of $m\ge2$ qubits, $W_I=\sum_{i\in I}|e_i\rangle$ for $I\subseteq C$. (a) $\Pi=\frac12(I-Z_C^{\otimes m})$ fixes $W_m\otimes\Psi$, and for an optimal decomposition $T$ of $W_m\otimes\Psi$ the vectors $\Pi t$ ($t\in T$) form an optimal decomposition whose terms are supported on odd-weight strings of $C$. (b) $R_I=\langle0|_{C\setminus I}\otimes I_R$ is admissible with $R_I(W_m\otimes\Psi)=W_I\otimes\Psi$; hence $\chi(W_l\otimes\Psi)\le\chi(W_{m}\otimes\Psi)$ for $2\le l\le m$. (c) If every $t\in T$ is supported on odd strings of $C$ and $S_t=\{i:e_i\in\pi_C(\mathrm{supp}\,t)\}$, then $I\subseteq S_t$ implies that $R_It$ has $C$-support exactly the odd strings inside $I$, and for $I$ a uniform $l$-subset of $C$, $\mathbb E|\{t:I\not\subseteq S_t\}|\le l\,(|T|-\chi(\Psi))$. (d) For fixed $l\ge3$, if $\chi(W_l\otimes W_m^{\otimes j})\ge(1+\delta)\chi(W_m^{\otimes j})$ for all $(m,j)$ in the range of S38190, then TG$'$ (S38190) holds with the same constants.

## Description

Proof: (a) Pauli projector, $W_m$ has odd weight, optimality. (b) $\langle0^{C\setminus I}|W_m=W_I$. (c) The flat $\pi_C(\mathrm{supp}\,t)\cap\{x_{C\setminus I}=0\}$ lies in the odd strings of $I$ and contains their affine hull; union bound with $\sum_t(m-n_t)\le m(|T|-\chi(\Psi))$ (S38251(a)). (d) From (b). Meaning: a stall is hereditary (the same terms, restricted, nearly absorb $W_l$ for every $l\le m$), and arguments that use boundedly many units of the new block at once prove growth under a fixed-size W block, which at $j=1$, $l=3$ is the open question whether adding $W_3$ to $W_b$ costs a constant factor (round 52's $\lambda(3)$, as recorded in `attacks/round58-tower-growth/05-referee-01.md` §1.2), although TG$'$ at $j=1$ is known (S37700); and bounded magic blocks can be absorbed ($\chi(T\otimes T)=\chi(T)$). Monotonicity in (b) is also in S38290 (not re-read).

## Evidence

`attacks/round59-bk-star/02-entangled-regime.md` §1.2 (Lemma 2).

## History

- 2026-11-23 created in round 59 by line 02.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); deprecated in favour of S38850 (referee).
