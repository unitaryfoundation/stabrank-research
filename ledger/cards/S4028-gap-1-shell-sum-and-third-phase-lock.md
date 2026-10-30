---
id: S4028
aliases: [S4028]
kind: theorem
title: Gap 1 on a deep 3-cell - shell sum formula and third phase lock modulo varpi squared
status: proved
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2401]
assumes: []
concludes: []
related: [S2641, S3246]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round35-repair/W2-L-note.md#s2641]
referees: []
superseded_by:
tags: [round35, deep-3-cell, valuation-gap, phase-locking]
lean:
statement_sha: 667cbe9d1b1a01fc
---

## Statement

In the setting of [[S2401]], let all pieces of $H_{\mathrm{deep}}$ be $\varpi^3$-normalized by [[S2342]](1), and let $T=\{l_1,l_2,l_3\}\in\binom{H_{\mathrm{deep}}}3$ have $C_T^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$, $e_1=e_2$, $e_3=e_1-1\ge e_{\mathrm{sh}}+2$. At every $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$ there is $s(x)\in\{\pm1\}$ with $\tau_{l_2}(x)=s(x)i\,\tau_{l_1}(x)$, and
$$\tau_{l_1}(x)+\tau_{l_2}(x)=\varpi\,i^{(s(x)-1)/2}\tau_{l_1}(x),\qquad\tau_{l_3}(x)\equiv-i^{(s(x)-1)/2}\tau_{l_1}(x)\pmod{\varpi^2R}.$$

## Description

Clause 3 of S2641, which is correct (route 18 Theorem 2.1(3)). Equivalently $\varpi^{-e_1}\Sigma_{e_1}(x)+\varpi^{-e_3}\Sigma_{e_3}(x)\in\varpi^{-(e_3-2)}R$: simultaneous shell subtraction drops the depth by $3$. Used by S4029 at $\delta=1$.

## Evidence

- Route 18, Theorem 2.1(3) and its proof.
- `attacks/round35-repair/W2-L-note.md`, section S4026-S4028.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S2641 clause 3.
