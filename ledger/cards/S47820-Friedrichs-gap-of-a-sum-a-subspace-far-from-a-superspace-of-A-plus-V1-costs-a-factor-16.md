---
id: S47820
aliases: [S47820]
kind: lemma
title: Friedrichs gap of a sum - if A and V1 lie in W and V2 is theta-far from W, then mu(A, V1+V2) >= mu(A, V1)(1-theta)/16
status: deprecated
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-sum-gap-windows
uses: [S46461]
assumes: []
concludes: []
related: [S46466, S46463, S43460, S43461]
proofs: [attacks/auto-S46463-sum-gap-windows/README.md#02-proof-sum-gap]
referees: []
superseded_by: S47822
tags: [Friedrichs-floor, linear-algebra]
lean:
statement_sha: 0a158f5210817b36
---

## Statement

Let $\mu$ be as in [[S46461]]. Let $A$, $W$, $V_1$, $V_2$ be subspaces of a finite-dimensional Hilbert space with $A\subseteq W$ and $V_1\subseteq W$, and suppose there is $\theta<1$ with $\|P_Wb\|^2\le\theta\|b\|^2$ for every $b\in V_2$. Then
$$\mu(A,V_1+V_2)\ \ge\ \tfrac1{16}\,\mu(A,V_1)\,(1-\theta).$$

## Description

A tool for Friedrichs floors of sums, toward FF [[S46463]] and the gap questions around SPLIT [[S43460]].

Proof: take $a\in(V_1+V_2)\ominus(A\cap(V_1+V_2))$ with $\|a\|=1$, write $a=a_1+a_2$, and put $t=\|a_2\|$.
- Since $W^\perp\subseteq A^\perp$, we get $\|P_{A^\perp}a\|\ge\|P_{W^\perp}a_2\|\ge\sqrt{1-\theta}\,t$.
- Split $a_1=p+q$ along $A\cap V_1$. Orthogonality of $a$ to $p$ forces $\|p\|\le t$. So $\|P_{A^\perp}a\|\ge\sqrt{\mu(A,V_1)}(1-2t)-t$.
- Comparing the two bounds at the threshold $t=\sqrt{\mu}/4$ gives the claim.

It needs no basis and no determinant, unlike the product of distances in [[S46466]](1). The cost is a constant factor per application, so $p$ nested applications lose $16^{-p}$. Used by S47821 to glue windows of support dimension that are each conditioned on their own.

## History

- 2026-12-09 stated and proved by agent E (run 153, claim PR 228).
- 2026-12-09 the fresh-context referee (`03-referee-S47820-S47821.md`) found the Statement false in a degenerate case. With $V_2=0$ the hypothesis holds for every $\theta$, and $A=W=V_1=V_2=0$ with $\theta=-100$ gives $1\ge101/16$. The proof uses $\theta\ge0$. The referee confirmed every other step under $0\le\theta<1$. Deprecated, superseded by S47822, which adds $0\le\theta$.
