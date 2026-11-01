---
id: S4481
aliases: [S4481]
kind: theorem
title: every symmetric function has real full-support rank at most 2^((n+1)/2) or 3 2^(n/2-1); fs(D^n_k) <= 2^ceil(n/2) with no binomial loss; exact S_fs(n) for n <= 4
status: refereed
priority: high
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0004, S0300, S2385, S4480]
assumes: []
concludes: []
related: [S1482, S2107, S4283, S4484, S0335]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T07.md]
superseded_by:
tags: [full-support, spanning, upper-bound, symmetric, Dicke, round39]
lean:
statement_sha: 1e80c51d23d8b16b
---

## Statement

With $S_{\mathrm{fs}}$, $S^{\mathbb R}_{\mathrm{fs}}$ as in S4480, $\mathrm{fs}(f)=S_{\mathrm{fs}}(\mathbb Cf)$ and $\mathrm{fs}^{\mathbb R}(f)=S^{\mathbb R}_{\mathrm{fs}}(\mathbb Cf)$ for $f\ne0$, and for every $n\ge1$:

1. $S_{\mathrm{fs}}(n)\le S^{\mathbb R}_{\mathrm{fs}}(n)\le2^{(n+1)/2}$ for $n$ odd and $\le3\cdot2^{n/2-1}$ for $n$ even. So every symmetric function on $\mathbb F_2^n$ has $\mathrm{fs}^{\mathbb R}$ at most this.
2. The span of the layer indicators of odd weight has $S^{\mathbb R}_{\mathrm{fs}}\le2^{\lceil n/2\rceil}$.
3. For $0\le k\le n$: $\mathrm{fs}(D^n_k)\le\mathrm{fs}^{\mathbb R}(D^n_k)\le2^{\lceil n/2\rceil}$, unless $n$ and $k$ are both even with $2\le k\le n-2$, and then $\mathrm{fs}(D^n_k)\le\mathrm{fs}^{\mathbb R}(D^n_k)\le3\cdot2^{n/2-1}$.
4. $S_{\mathrm{fs}}(n)=S^{\mathbb R}_{\mathrm{fs}}(n)=n+1$ for $n\le3$, $S_{\mathrm{fs}}(4)=S^{\mathbb R}_{\mathrm{fs}}(4)=6$, and $S_{\mathrm{fs}}(n)\ge n+2$ for $n\ge4$.

## Description

Replaces the bound $\binom nkQ(n)$ of the round 39 brief by one with no dependence on $k$, as good as the known upper bound $Q(n)\le2^{\lceil n/2\rceil}$ of [[S2385]] up to the factor $\frac32$. It is a comparison with that upper bound, not with $Q(n)$ itself. MOD$_3$ and majority of [[S1482]] are covered.

Proof. Induct by [[S4480]](5) from $S^{\mathbb R}_{\mathrm{fs}}(1)=2$ and $S^{\mathbb R}_{\mathrm{fs}}(2)=3$, with the symmetric real phases $1,(-1)^{x_1+x_2},(-1)^{x_1x_2}$. Item 2: [[S4480]](2) mixes only $w$ and $w-2$, and the base cases $n=1,2$ are one function with two phases. Item 3: items 1, 2, and for $k\in\{0,n\}$ the tensor bound on a point indicator. Item 4: dimension, and for $n\ge4$ a space of dimension $n+1$ would equal $\mathrm{Sym}_n$ and be spanned by symmetric phases $i^{\ell|x|}(-1)^{b\binom{|x|}2}$, which agree on weights 0 and 4, so they miss $\mathbf 1^n_0$.

Checks: $n=2$, $k=1$: 2, exact. $n=4$, $k=1$: 4, exact by S4485. $n=4$, $k=2$: bound 6, while [[S4480]](2) gives at most 4 by hand, so the factor $\frac32$ is not always needed.

By the argument of [[S0335]], $S_{\mathrm{fs}}(n)=\mathrm{fs}(t^{|\cdot|})$ for all but finitely many $t$: the full-support rank of a generic product state.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 2.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T07.md`): Correct. Base spans, induction constants, odd span, every $(n,k)$ case, and $S_{\mathrm{fs}}(4)=6$ recomputed. Dimension argument forces symmetric phases, which agree on weights 0 and 4. |
- 2026-10-31 For fixed $k$ the trivial bound $\binom nk E(n)\le\binom nk2^{0.468n+O(1)}$ from S4532 is smaller than this bound. It gains near $k=n/2$ and for arbitrary symmetric functions.
