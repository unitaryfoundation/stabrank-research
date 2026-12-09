---
id: S47822
aliases: [S47822]
kind: lemma
title: Friedrichs gap of a sum (corrected) - if A and V1 lie in W and V2 is theta-far from W with 0 <= theta < 1, then mu(A, V1+V2) >= mu(A, V1)(1-theta)/16
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-sum-gap-windows
uses: [S46461]
assumes: []
concludes: []
related: [S47820, S46466, S46463, S43460, S43461]
proofs: [attacks/auto-S46463-sum-gap-windows/README.md#02-proof-sum-gap]
referees: [attacks/auto-S46463-sum-gap-windows/referees.md#03-referee-s47820-s47821]
superseded_by:
tags: [Friedrichs-floor, linear-algebra]
lean:
statement_sha: 0574f80a332b6aec
---

## Statement

Let $\mu$ be as in [[S46461]]. Let $A$, $W$, $V_1$, $V_2$ be subspaces of a finite-dimensional Hilbert space with $A\subseteq W$ and $V_1\subseteq W$, and suppose there is $\theta$ with $0\le\theta<1$ and $\|P_Wb\|^2\le\theta\|b\|^2$ for every $b\in V_2$. Then
$$\mu(A,V_1+V_2)\ \ge\ \tfrac1{16}\,\mu(A,V_1)\,(1-\theta).$$

## Description

This corrects [[S47820]], which allowed $\theta<0$. Its Statement fails when $V_2=0$ and $\theta<0$.

A tool for Friedrichs floors of sums, toward FF [[S46463]] and the gap questions around SPLIT [[S43460]].

Proof: take $a\in(V_1+V_2)\ominus(A\cap(V_1+V_2))$ with $\|a\|=1$, write $a=a_1+a_2$ (unique, since $V_2\cap W=0$), and put $t=\|a_2\|$.
- Since $W^\perp\subseteq A^\perp$, we get $\|P_{A^\perp}a\|\ge\|P_{W^\perp}a_2\|\ge\sqrt{1-\theta}\,t$.
- Split $a_1=p+q$ along $A\cap V_1$. Orthogonality of $a$ to $p$ forces $\|p\|\le t$. So $\|P_{A^\perp}a\|\ge\sqrt{\mu(A,V_1)}(1-2t)-t$.
- Comparing the two bounds at the threshold $t=\sqrt{\mu}/4$ gives the claim. The case $t<\sqrt\mu/4$ uses $\theta\ge0$.

It needs no basis and no determinant, unlike the product of distances in [[S46466]](1). The cost is a constant factor per application, so $p$ nested applications lose $16^{-p}$. Used by [[S47821]] to glue windows of support dimension that are each conditioned on their own.

## History

- 2026-12-09 stated by agent E (run 153, claim PR 228). It replaces S47820 after the referee found the degenerate case $\theta<0$, $V_2=0$.
- 2026-12-09 refereed. The fresh-context referee of S47820 and S47821 (`03-referee-S47820-S47821.md`) checked the proof under $0\le\theta<1$:
  - the decomposition and $V_2\cap W=0$;
  - $\|p\|\le t$;
  - both bounds, the split at $t=s/4$ and the constant $\frac1{16}$;
  - the conventions when $\mu=1$.

  Every step holds, and the proof is unchanged apart from a line noting where $\theta\ge0$ is used.

  Novelty: no other card states this lemma; S46466, S43461, S46461 and S47660 are different.
