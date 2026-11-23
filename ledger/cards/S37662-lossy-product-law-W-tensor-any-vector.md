---
id: S37662
aliases: [S37662]
kind: theorem
title: lossy product law - chi(W_a tensor Phi) >= (a^2 chi(Phi))^(2/5) 2^(-O(sqrt log(a chi(Phi)))) for every nonzero vector Phi
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S37661, S37384, S37382, S36660, S36820, S0030]
assumes: []
concludes: []
related: [S37385, S33303, S33306, S37663, S37664]
proofs: [attacks/round57-layer-three/01-product-law.md]
referees: []
superseded_by: S37700
tags: [W-state, product, third-layer, lower-bound, polynomial, NORM-BASED, cluster]
lean:
statement_sha: c3cc5f7fe7c15417
---

## Statement

There is an absolute constant $C$ such that for every integer $a\ge1$ and every nonzero vector $\Phi$ on qubits disjoint from those of $W_a$,
$$\chi(W_a\otimes\Phi)\ \ge\ \big(a^2\chi(\Phi)\big)^{2/5}\,2^{-C\sqrt{\log_2(2a\chi(\Phi))}}.$$

## Description

The descent of [[S37385]] with the second factor arbitrary. With $\kappa=\chi(\Phi)$, $K=\chi(W_a\otimes\Phi)$ and fresh optimal (zero-sum free) decompositions $T_i$ of $W_{a-2i}\otimes\Phi$, $i<\lfloor a/4\rfloor$: the slice count [[S37661]](b) gives a term with $A$-projection $\pi\ge\frac{a\kappa}{2K}-1$; cheap clusters [[S37384]] (setting of [[S37382]] with $B$ the $W$-block, valid for any vector vanishing on $Y_B$) give one Pauli with two $X$-ones in the block fixing $k+1\gtrsim\pi/(\Lambda(K)\log K)$ terms; the R5 move [[S37661]](a) gives $K_{a-2i}\ge k+1+K_{a-2i-2}$. Summing, $K^2\Lambda(K)\log^2K\gtrsim a^2\kappa$, and $\Lambda(N)=N^{1/2}2^{O(\sqrt{\log N})}$. At $\Phi=W_m$, $a=m$ it is S37385. It beats both trivial bounds $\kappa$ and $\lceil a/2\rceil$ exactly when $\sqrt a\lesssim\kappa\lesssim a^{4/3}$. NORM-BASED through S37382 (Lemma Q, S2303(2)); vacuous at computable sizes. Limits: [[S37664]] (the route cannot pass $a\sqrt\kappa$; uniform in $\Phi$). Consequences: [[S37663]] (third layer $n^{32/25-o(1)}$).

## Evidence

`attacks/round57-layer-three/01-product-law.md`, Section 1.2 (Theorem PD), with Section 1.1.

## History

- 2026-11-23 created in round 57 by line 01 (product law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); deprecated in favour of S37700 (referee).
