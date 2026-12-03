---
id: S44940
aliases: [S44940]
kind: theorem
title: Spans of s full-support phases whose quadratic classes take at most L values have tau(V) <= (4/3)(2L)^(3^(L-1)-1) s^(3^(L-1)), uniformly in n - S4580 holds for every c > 0 on spans with at most (c - o(1)) log_3 s classes
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S4580-few-classes
uses: [S0001, S4490, S4540, S4547, S44620, S44860]
assumes: []
concludes: []
related: [S4580, S4545, S40647, S43742]
proofs: [attacks/auto-S4580-few-classes/README.md#01-few-classes]
referees: [attacks/auto-S4580-few-classes/referees.md#02-referee-s44940]
superseded_by:
lean:
tags: [conditioning, phase-basis, superspace, full-support, quadratic-phases, NORM-BASED]
statement_sha: f6906b385c8a7b40
---

## Statement

Let $p_1,\dots,p_s$ be phases on $\mathbb F_2^n$, that is, unimodular multiples of normalised phases in the sense of [[S4490]], and let $V=\mathrm{span}\{p_j\}$. Suppose the classes of the $p_j$ ([[S4490]]) take at most $L$ distinct values. Then $V$ lies in a space $W$ with a basis of phases such that $\dim W\le(2L)^{3^{L-1}-1}s^{3^{L-1}}$ and $\lambda^*(W)>3/4$, with $\lambda^*$ as in [[S4540]]. Hence $\tau(V)\le\frac43(2L)^{3^{L-1}-1}s^{3^{L-1}}$ for every $n$, with $\tau$ as in [[S4547]].

Moreover, for every $c>0$: if the number of distinct classes is at most $1+\log_3(s^c/\log_2(2s))$, then $\tau(V)\le2^{1+2s^c}$.

## Description

**Proof** (`attacks/auto-S4580-few-classes/README.md#01-few-classes`). NORM-BASED.
- A phase of class $B$ is, under the isometry $f\mapsto2^{-n/2}\sum_xf(x)|x\rangle$, a full-support stabilizer state with stabilizer group modulo phases $\Lambda_B=\{(y,By)\}$. This follows from $\phi(x\oplus y)=\phi(x)\phi(y)(-1)^{x^TBy}$. Distinct classes give distinct Lagrangians, at distance $\mathrm{rank}(B+B')$ in the sense of [[S44620]].
- Conversely, every state with Lagrangian $\Lambda_B$ is a phase of class $B$: the $2^n$ phases $\phi(-1)^{u\cdot x}$ already fill the orthonormal basis of that Lagrangian.
- The frame $U$ of [[S44860]], as its proof builds it, uses only bases of the input Lagrangians. It is therefore a set of phases, with Gram eigenvalues in $(3/4,5/4)$ and the size bound of [[S44860]]. Its span is the required $W$.

**What it says for [[S4580]].**
- S4580 asks for $\tau(V)\le2^{O(s^c)}$ with $c<\frac12$ on every span of $s$ phases. This card proves it, with every $c>0$, on spans whose phases have at most $(c-o(1))\log_3s$ quadratic classes. For a bounded number of classes, $\tau$ is polynomial in $s$.
- The parameter is the number of classes, not a block structure. Product phases ([[S4545]]) have diagonal classes and may have up to $\min(s,2^n)$ of them, so the two results are complementary.

**Conventions.** The Statement assumes $s\ge1$ and $L\ge1$. For $s=0$ the bound would read $\tau(\{0\})\le0$, and $\lambda^*$ of the zero space is not defined. The proof gives the strict bound $\tau(V)<\frac43|U|$.

**What it does not say.**
- A general span of $s$ phases may have $s$ classes, where the bound is useless. S4580 stays open.
- For two or more classes the polynomial exponent is $3^{L-1}\ge3$. So no capture exponent below $\frac52$ follows (compare the Description of [[S4580]]).

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S4580, pull request 154); awaiting a referee.
- 2026-12-03 fresh-context referee `02-referee-S44940`: Correct, with no required fixes.
  - It re-derived the isometry, Lemma 1 (operator identity, $L_{Jp}=\Lambda_B$, $D=\mathrm{rank}(B+B')$) and Lemma 2.
  - It checked against the proof file of [[S44860]] that every frame element keeps an input Lagrangian.
  - It also checked the Gram transfer, $\lambda^*(W)>3/4$, the Corollary arithmetic, the product-phase remark, and the cases $n=1,2$ with $L=1,2$.
  - Optional fixes 1-3 are applied: the stronger property is recorded in S44860's Description, $s\ge1$ is noted here, and a pointer for $D$ is added. Status refereed.
