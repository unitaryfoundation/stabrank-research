---
id: S38097
aliases: [S38097]
kind: theorem
title: DICH implies S0622 at k = 3 - chi(W_m^(x)3) >= min(m^(3-delta), c0 (floor(m/2)-1) m^(1+eps)) and chi(D^n_3) >= n^(2 + min(eps, 1-delta) - o(1))
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941, S34130]
assumes: [S38220]
concludes: [S0622]
related: [S37942, S37943, S37781]
proofs: [attacks/round57-layer-three/13-beating-products.md]
referees: []
superseded_by: S38221
tags: [W-state, third-layer, reduction, dichotomy]
lean:
statement_sha: c7899b9c9a56d356
---

## Statement

If [[S38096]] holds with constants $\delta\in(0,1)$, $\epsilon>0$, $c_0>0$, then for all large $m$
$$\chi(W_m\otimes W_m\otimes W_m)\ \ge\ \min\big(m^{3-\delta},\ c_0(\lfloor m/2\rfloor-1)\,m^{1+\epsilon}\big),$$
and $\chi(D^n_3)\ge n^{2+\min(\epsilon,1-\delta)-o(1)}$; in particular [[S0622]] holds at $k=3$.

## Description

Proof. Contracting $m-c$ qubits of the third block with $\langle0|$ maps $W_m^{\otimes3}$ to $W_m\otimes W_m\otimes W_c$ and stabilizer states to stabilizer states or $0$, so $\chi(W_m^{\otimes3})\ge\chi(W_m\otimes W_m\otimes W_c)$. If some $c\in[\lceil m/2\rceil+2,m]$ has $\chi(W_m\otimes W_m\otimes W_c)>m^{3-\delta}$, the bound holds. Otherwise S38096 gives, at every such $c$, the hypothesis of the descent [[S37941]] with $\Phi=W_m\otimes W_m$, $a=m$, $g=c_0m^{1+\epsilon}$, and S37941 gives $\chi(W_m^{\otimes3})\ge(\lfloor m/2\rfloor-1)c_0m^{1+\epsilon}$. Transfer to the Dicke layer: $\chi(D^n_3)\ge\chi(W_{\lfloor n/3\rfloor}^{\otimes3})$ ([[S34130]], as used in [[S37781]]). Both exponents $3-\delta$ and $2+\epsilon$ exceed $2$.

Same template as [[S37943]] (ESM implies S0622); the size condition costs only the first branch of the minimum.

## Evidence

`attacks/round57-layer-three/13-beating-products.md`, Section 1.6 (Theorem 5).

## History

- 2026-11-23 created in round 57 by line 13.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S38221 (referee).
