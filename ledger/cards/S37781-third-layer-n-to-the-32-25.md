---
id: S37781
aliases: [S37781]
kind: theorem
title: third layer at least n^(32/25 - o(1)) - chi(W_m^(x)3) and chi(D^n_3) exceed n^(32/25 - o(1)); layer k exponent beta_k = 4/3 - (2/15)(2/5)^(k-2)
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0004, S37700, S37385, S34130, S33285]
assumes: []
concludes: []
related: [S0622, S33281, S34138, S37782, S35511]
proofs: [attacks/round57-layer-three/04-layer-three-adversary.md]
referees: []
superseded_by: S37820
tags: [Dicke, W-state, third-layer, lower-bound, polynomial, NORM-BASED]
lean:
statement_sha: 640e2518b30a2f3d
---

## Statement

Let $\Gamma_k(m)=\chi(W_m^{\otimes k})$ ($\Gamma_1(m)=\lceil m/2\rceil$) and $D(K)$ as in [[S37780]]. Then:
(a) $23\,\Gamma_k(m)^2D(\Gamma_k(m))\ge m^2\,\Gamma_{k-1}(m)$ for all $k\ge2$, $m\ge20$;
(b) $\chi(W_m\otimes W_m\otimes W_m)\ge m^{32/25-o(1)}$ and $\chi(D^n_3)\ge n^{32/25-o(1)}$;
(c) for every fixed $k\ge2$, $\Gamma_k(m)\ge m^{\beta_k-o(1)}$ and $\chi(D^n_k)\ge n^{\beta_k-o(1)}$ with $\beta_2=\frac65$, $\beta_k=\frac{4+2\beta_{k-1}}5=\frac43-\frac2{15}\big(\frac25\big)^{k-2}$.

## Description

Raises the third-layer exponent from $\frac65$ (restriction from [[S37385]]) to $\frac{32}{25}=1.28$, and the fourth to $\frac{164}{125}$. (a) is [[S37780]](c) with $\Phi=W_m^{\otimes(k-1)}$: a decomposition of $W_m^{\otimes k}$ with $K$ terms has (slice count on one block) a term of block projection $\ge m\Gamma_{k-1}(m)/(2K)$, and while this exceeds $\Lambda(K)\approx\sqrt K$ by a power of $m$ the cheap clusters of [[S37384]] plus the R5 move remove many terms per two coordinates. So $K^{5/2+o(1)}\ge m^2\Gamma_{k-1}$. Induction from $\gamma(m,m)\ge m^{6/5-o(1)}$; transfer $\chi(D^n_k)\ge\Gamma_k(\lfloor n/k\rfloor)$ by block parity projection ([[S34130]]); equivalently for $k=3$ via $W_a\otimes D^b_2$ and the split [[S33285]].

Any second-layer exponent $\beta<\frac43$ gives the third layer $\frac{4+2\beta}5>\beta$; the method caps at $\frac43$ ([[S37782]]), far from [[S0622]]. Possible duplicate of round-57 line 03 (layer-3 block reach for the closure); merge. NORM-BASED through [[S37382]], [[S37384]]; vacuous at computable sizes.

## Evidence

`attacks/round57-layer-three/04-layer-three-adversary.md`, Section 1.2 (Theorem B).

## History

- 2026-11-23 created in round 57 by line 04 (third-layer adversary).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S37820 (referee).
