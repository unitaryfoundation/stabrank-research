---
id: S44542
aliases: [S44542]
kind: theorem
title: reduction - a positive answer to IN-SPAN (S43822) with constants A, C gives IN-FID (S44540) with constants A, C+1
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S42120-in-span-fidelity
uses: [S0001]
assumes: [S43822]
concludes: [S44540]
related: [S43823, S44541]
proofs: [attacks/auto-S42120-in-span-fidelity/README.md#01-in-span-fidelity]
referees: [attacks/auto-S42120-in-span-fidelity/referees.md#03-referee-s44542]
superseded_by:
tags: [conditioning, reduction]
lean:
statement_sha: ca168e46f8badaa5
---

## Statement

If [[S43822]] has a positive answer with constants $(A,C)$, then [[S44540]] has a positive answer with constants $(A,C+1)$: every unit vector $u$ in a span $W$ of $k$ unit stabilizer states has $|\langle s|u\rangle|^2\ge A^{-1}k^{-C-1}$ for some unit stabilizer state $s\in W$.

## Description

**Proof** (`attacks/auto-S42120-in-span-fidelity/README.md#01-in-span-fidelity`, Theorem 4). NORM-BASED.
- Take the in-span basis $b_1,\dots,b_d$ ($d\le k$) given by [[S43822]], with Gram $G$ and $\lambda=\lambda_{\min}(G)\ge A^{-1}k^{-C}$. Write $u=\sum c_ib_i$, so $c^*Gc=1$.
- The overlaps are $g=Gc$. Since $G^2\succeq\lambda G$, $\|g\|^2=c^*G^2c\ge\lambda$.
- So some $b_i$ has $|\langle b_i|u\rangle|^2\ge\lambda/d\ge A^{-1}k^{-C-1}$.

**Remarks** (referee):
- The list spanning $W$ may be linearly dependent or repeat states. [[S43822]] is applied to its span with the same $k$; with $k''\le k$ distinct states, $A^{-1}k''^{-C}\ge A^{-1}k^{-C}$ since $C\ge0$.
- The bound actually proved is the sharper $F_W(u)\ge\lambda_{\min}/\dim W$.

With [[S44541]](2) this re-derives [[S43823]] with the same degree $C+1$. IN-FID sits between IN-SPAN and [[S42120]].

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S42120, PR 141); awaiting a referee.
- 2026-12-03 fresh-context referee `03-referee-S44542.md`: Correct, with no required fixes. It checked the quantifiers (dependent lists, $\dim W\le k$), the normalisation, $G^2\succeq\lambda G$, the constants and $k=1$. Its optional remarks are added to the Description. Status set to refereed.
