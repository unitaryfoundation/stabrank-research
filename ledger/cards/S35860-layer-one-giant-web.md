---
id: S35860
aliases: [S35860]
kind: theorem
title: layer-1 giant web - J_m is a combination of at most 2 m ceil(log2 m) stabilizer states avoiding weight 1, so W_m has a decomposition of 2 + 2 m ceil(log2 m) terms in which only the sieve pair meets weight 1
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030]
assumes: []
concludes: []
related: [S32863, S32865, S32869, S35540, S34880]
proofs: [attacks/round54-second-layer/03-adversary.md]
referees: []
superseded_by: S36060
tags: [W-state, junk, giant-web, construction, layer-1]
lean:
statement_sha: 9139e77d329910f4
---

## Statement

For $m\ge1$ let $\Lambda_1=\{x\in\mathbb F_2^m:|x|=1\}$, $\mathrm{Odd}_m=\{x:|x|\text{ odd}\}$, $\sigma_m=\mathbf 1_{\{|x|\equiv1\ (4)\}}$ and $J_m=\mathbf 1_{\{|x|\equiv1\ (4),\ |x|\ge5\}}$. Let $\alpha(m)$ be the least number of affine flats whose disjoint union is $\mathrm{Odd}_m\setminus\Lambda_1$. Then:
(a) $\alpha(1)=\alpha(2)=0$ and $\alpha(a+b)\le\alpha(a)+\alpha(b)+a+b-2$ for $a,b\ge1$; hence $\alpha(m)\le m\lceil\log_2m\rceil$;
(b) $J_m=\sigma_m\mathbf 1_{\mathrm{Odd}_m\setminus\Lambda_1}$ is a linear combination of at most $2\alpha(m)$ stabilizer states whose supports are disjoint from $\Lambda_0\cup\Lambda_1$;
(c) $W_m=\frac12\mathbf 1_{\mathrm{Odd}_m}-\frac i2S^{\otimes m}\mathbf 1_{\mathrm{Odd}_m}-J_m$ is a decomposition of $W_m$ into at most $2+2m\lceil\log_2m\rceil$ stabilizer states of which exactly two, both of support dimension $m-1$, have support meeting $\Lambda_1$.

## Description

A giant web at layer 1: two full-dimensional terms carry the whole target, their junk $J_m$ ($2^{m-3}$ points) is cancelled exactly by high-dimensional terms that never touch the support of $W_m$, at a factor $\log_2m$ over $\chi(W_m)=\lceil m/2\rceil$ ([[S0030]]).

Proof of (a): split $z=(x,y)$; a point of $\mathrm{Odd}\setminus\Lambda_1$ has $y=0$, or $x=0$, or ($x$ odd, $y\ne0$ even), or ($x\ne0$ even, $y$ odd); the last two sets are $\mathrm{Odd}_a\times(\mathrm{Even}_b\setminus0)$ and its mirror, each partitioned by the staircase $V\setminus0=\bigsqcup_j(w_j+\mathrm{span}(w_1,\dots,w_{j-1}))$ into $b-1$, resp. $a-1$, flats, all of weight $\ge3$. (b): on odd $x$, $\sigma_m=\frac12(1-i\cdot i^{|x|})$, so $\sigma_m\mathbf 1_F=\frac12(\mathbf 1_F-iS^{\otimes m}\mathbf 1_F)$ for every flat $F\subseteq\mathrm{Odd}_m$, two stabilizer states on $F$; and odd weight $\ge3$ with $|x|\equiv1$ forces $|x|\ge5$. (c): $\sigma_m=W_m+J_m$.

Consequences: W-stability cannot hold at excess $C(m)m$ with $C(m)\ge2\lceil\log_2m\rceil+3$ (S35862(c)); the question whether the logarithm is needed is S35863. At layer 2 the same splitting returns the bipartite recursion and the cross block is a product of two layer-1 junk vectors (S35865), so these webs do not give sub-quadratic decompositions of $D^n_2$. Consistent with [[S32863]] (upper bound on low-dimensional terms) and with [[S32865]], [[S32869]] (at most $(\frac12+\epsilon)m$ terms).

## Evidence

`attacks/round54-second-layer/03-adversary.md`, Section 1.2 (Lemma 1.2, Theorem 1.3).

## History

- 2026-11-22 created in round 54 by line 03.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); deprecated in favour of S36060 (referee).
