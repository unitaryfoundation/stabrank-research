---
id: S39521
aliases: [S39521]
kind: theorem
title: point reduction - a nonzero sum of s Z4-quadratic phases on F2^n with support S restricts to delta_0 on n - ceil(log2 S) bits, so fs(|0^(n - ceil(log2 S))>) <= s; support-only uncertainty, for skeleton sums or any sums, is equivalent to the AND bound
status: deprecated
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S2303]
assumes: []
concludes: []
related: [S39520, S39522, S2301, S38253]
proofs: [attacks/round60-skeleton-uncertainty/04-embedding-adversary.md]
referees: []
superseded_by: S39401
tags: [uncertainty, AND, full-support, restriction, QUP]
lean:
statement_sha: dfb87ce3f35a4aaa
---

## Statement

Let $g:\mathbb F_2^n\to\mathbb C$ be nonzero and a linear combination of $s$ $\mathbb Z_4$-quadratic phases (as in S2303(2)), and $S=|\mathrm{supp}\,g|$. Then $\mathrm{fs}(|0^{\,n-\lceil\log_2S\rceil}\rangle)\le s$.

## Description

Proof.
- Fix $x_0\in\mathrm{supp}\,g$, $c=\lceil\log_2S\rceil$, and a uniform linear subspace $L$ of codimension $c$.
- A fixed nonzero vector lies in $L$ with probability $\frac{2^{n-c}-1}{2^n-1}<2^{-c}$. The union bound over the $S-1<2^c$ other support points gives an $L$ with $(x_0+L)\cap\mathrm{supp}\,g=\{x_0\}$.
- On $x_0+L\cong\mathbb F_2^{n-c}$ the $s$ phases stay $\mathbb Z_4$-quadratic: the integer lift of $y_1\oplus\dots\oplus y_k$ is $\sum y_i-2\sum_{i<j}y_iy_j$ mod 4. Their sum is $g(x_0)\delta_{x_0}$.

This is the standard restriction argument; S2303(3) is its case $S=1$. Novelty is not claimed. It is carded because it settles the line-04 question for every support-only formulation.

Consequences (two lines each):
- **QUP forms agree.** "$\mathrm{fs}(|0^N\rangle)\ge(N/C)^{1/\gamma}$ for all $N$" (AND form) implies "$n-\log_2|\mathrm{supp}\,g|\le Cs^\gamma+1$ for every nonzero sum of $s$ phases" (support form), and the support form applied to $\delta_0$ gives back the AND form.
- **Support-only skeleton uncertainty is QUP.** The domain $O^J$ of the W tower is an affine space of dimension $J(m-1)$, so a support-only bound on it, for all sums with support at most $m^J$, holds iff the AND form holds (with the same $\gamma$). The hard instance $\delta_0$ has support $1\le m^J$.
- **So a skeleton uncertainty principle that is easier than QUP must use more than the support size of the target:** the values of $W_m^{\otimes J}$ or the class of the terms. What that buys is bounded by S39522.
- Sinha–Lovitz (S2301, S2303) is support-only (peak to mean ratio). Any improvement of its exponent that keeps this form is an AND bound, i.e. line 05's target.

## Evidence

`attacks/round60-skeleton-uncertainty/04-embedding-adversary.md` §1.2.

## History

- 2026-11-23 created in round 60 by line 04 (embedding adversary).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); deprecated in favour of S39401 (referee).
