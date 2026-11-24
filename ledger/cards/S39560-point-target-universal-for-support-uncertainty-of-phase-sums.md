---
id: S39560
aliases: [S39560]
kind: theorem
title: point target is universal for support uncertainty - the support-uncertainty function of full-support phase sums equals the inverse of fs(|0^n>) within one bit
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0039]
assumes: []
concludes: []
related: [S2303, S0067, S4460, S4532, S2385]
proofs: [attacks/round60-skeleton-uncertainty/05-and-exponent.md]
referees: []
superseded_by: S39401
tags: [uncertainty-principle, full-support, AND, restriction, round60]
lean:
statement_sha: 52278bee46d0f14c
---

## Statement

Let $\mathrm{fs}(w)$ be the least number of Clifford phases on $\mathbb F_2^w$ (as in [[S0039]]) whose span contains $\delta_0$, with $\mathrm{fs}(0)=1$. Call $\phi:A\to\mathbb C$ a phase on an affine space $A$ over $\mathbb F_2$ if it is a nonzero constant times a Clifford phase in affine coordinates of $A$. Let $g\ne0$ be a linear combination of $K$ phases on an affine space $A$ of dimension $d$, and $S=\mathrm{supp}\,g$. Then $\mathrm{fs}(w)\le K$ for every integer $0\le w\le d-\log_2|S|$. Consequently, with $w^*(K)=\max\{w:\mathrm{fs}(w)\le K\}$ and $U(K)=\sup\log_2(2^d/|\mathrm{supp}\,g|)$ over all $d$ and all such $g$, one has $w^*(K)\le U(K)<w^*(K)+1$; and for every $\gamma>0$, $\sup_KU(K)/K^\gamma<\infty$ holds if and only if $\inf_{n\ge1}\mathrm{fs}(n)/n^{1/\gamma}>0$.

## Description

The support form of the quadratic uncertainty principle for full-support $\mathbb Z_4$-phase sums (the "absolute form" of round 60's brief, on any domain) is exactly the full-support rank of the point indicator: the AND case is not a special case of the exponent question but all of it. Proof: translate a point of $S$ to $0$; a union bound over $w$-dimensional subspaces (each nonzero vector lies in a fraction $(2^w-1)/(2^d-1)$ of them) gives $W$ with $W\cap S=\{0\}$ once $(|S|-1)(2^w-1)<2^d-1$, which holds for $w\le d-\log_2|S|$. Restricted to $W$, $g=g(0)\delta_0$ and each phase stays a phase. Tightness: $\delta_0^{(w)}\otimes1$. The peak analogue (span-uniform peak bounds are equivalent to the fidelity-$\frac12$ point problem) is the bootstrapping recorded in [[S0067]]; this card is the exact (support) counterpart. Search: no equivalent statement in the cards read (see the round file, section 0).

## Evidence

`attacks/round60-skeleton-uncertainty/05-and-exponent.md`, section 1.1.

## History

- 2026-11-23 created in round 60 by line 05.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); deprecated in favour of S39401 (referee).
