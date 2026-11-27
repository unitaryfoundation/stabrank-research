---
id: S37666
aliases: [S37666]
kind: theorem
title: the sharing law SH(theta) (S37665) implies the product law MW(theta) (S33303), hence S0622 with S37660
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37661, S0004]
assumes: [S37665]
concludes: [S33303]
related: [S37660, S33306, S37664, S0622]
proofs: [attacks/round57-layer-three/01-product-law.md]
referees: [attacks/round57-layer-three/08-referee-01.md]
superseded_by:
tags: [Dicke, third-layer, product, reduction]
lean:
statement_sha: 3cfda7d9894107c7
---

## Statement

If [[S37665]] holds with $\theta\in(\frac45,1]$ and $c_0>0$, then $\chi(W_a\otimes D^b_2)\ge\min(\frac{c_0}8,8^{-\theta})\,a^\theta\chi(D^b_2)$ for all $1\le a\le b$, $b\ge2$; that is, [[S33303]] holds with the same $\theta$.

## Description

Reduction card. Write $K_j=\chi(W_j\otimes D^b_2)$, $\kappa=\chi(D^b_2)$. For $a<8$: $K_a\ge\kappa\ge8^{-\theta}a^\theta\kappa$. For $a\ge8$ and $a_i=a-2i$, $0\le i<\lfloor a/4\rfloor$ (so $4\le a/2\le a_i\le a\le b$): take $T$, $M$ from S37665 at $(a_i,b)$; [[S37661]](a) gives $K_{a_i}\ge c_0a_i^{\theta-1}\kappa+K_{a_i-2}\ge c_0a^{\theta-1}\kappa+K_{a_i-2}$ (as $\theta\le1$). Telescoping, $K_a\ge\lfloor\frac a4\rfloor c_0a^{\theta-1}\kappa\ge\frac{c_0}8a^\theta\kappa$. With [[S37660]] this gives [[S0622]] at $k=3$ with every exponent below $\theta+\frac65$.

## Evidence

`attacks/round57-layer-three/01-product-law.md`, Section 2.

## History

- 2026-11-23 created in round 57 by line 01 (product law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/08-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
