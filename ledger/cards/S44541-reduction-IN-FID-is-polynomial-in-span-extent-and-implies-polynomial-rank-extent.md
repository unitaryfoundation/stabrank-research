---
id: S44541
aliases: [S44541]
kind: theorem
title: reduction - IN-FID (S44540) with constants A, C is equivalent to in-span extent at most A k^C, and gives S_opt(k) <= A k^C, a positive answer to S42120
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S42120-in-span-fidelity
uses: [S0001, S2301]
assumes: [S44540]
concludes: [S42120]
related: [S43823, S43822, S42121]
proofs: [attacks/auto-S42120-in-span-fidelity/README.md#01-in-span-fidelity]
referees: [attacks/auto-S42120-in-span-fidelity/referees.md#02-referee-s44541]
superseded_by:
tags: [extent, rank-extent, conditioning, reduction]
lean:
statement_sha: fa907719edf2e5db
---

## Statement

For a subspace $W$ of $(\mathbb C^2)^{\otimes n}$ let $\xi_W(v)=\min\{(\sum_s|c_s|)^2:v=\sum_sc_ss\}$, the minimum over finite combinations of unit stabilizer states $s$ lying in $W$. Let $A\ge1$ and $C\ge0$.

1. The following are equivalent:
   - (a) [[S44540]] holds with constants $(A,C)$;
   - (b) for every $n$, every span $W$ of $k\ge1$ unit stabilizer states and every $v\in W$, $\xi_W(v)\le Ak^C\|v\|^2$.
2. If they hold, then $\xi(v)\le Ak^C\|v\|^2$ for every nonzero $v$ with $\chi(v)\le k$, with $\xi$ the extent of [[S2301]]. That is, $\mathcal S_{\rm opt}(k)\le Ak^C$, a positive answer to [[S42120]] (for $C=0$, with any positive degree).

## Description

**Proof** (`attacks/auto-S42120-in-span-fidelity/README.md#01-in-span-fidelity`, Lemma 1 and Theorems 2 and 3).
- Lemma 1 is atomic-norm duality: for a finite spanning set $X$ of unit vectors in $E$, the least $\ell^1$ norm of a decomposition of $v$ equals $\max_{\omega\ne0}|\langle\omega|v\rangle|/\max_{x\in X}|\langle\omega|x\rangle|$. It follows from the supporting hyperplane theorem and the phase invariance of the unit ball.
- (a)$\Rightarrow$(b): apply Lemma 1 inside $W$ with $X$ the stabilizer states of $W$. Bound the denominator by (a) and the numerator by Cauchy–Schwarz.
- (b)$\Rightarrow$(a): $1=\langle u|u\rangle=\sum c_s\langle u|s\rangle\le\sqrt{\xi_W(u)}\max_s|\langle s|u\rangle|$.
- (2): a vector of rank $k'\le k$ lies in the span $W$ of its $k'$ terms, and $\xi\le\xi_W$.

**Reading.** The dual certificate $\omega$ of the extent only matters through $P_W\omega$. So a low-rank vector of large extent forces a vector of its own span with small fidelity to the stabilizer states of that span. Compared with [[S43823]], the route through IN-FID loses no degree.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S42120, PR 141); awaiting a referee.
- 2026-12-03 fresh-context referee `02-referee-S44541.md`: Correct, with no required fixes. It checked Lemma 1, both directions of (1) for each $(W,k)$ (dependent or repeated lists, $v=0$), part (2) with $k'\le k$ and $C\ge0$, the $C=0$ remark, and that $\xi_W$ and $\xi$ match $\Lambda_S^2$ of [[S2301]].
  - Optional readings, added here since the Statement is sealed: stabilizer states differing by a phase are merged, so the minimum defining $\xi_W$ is over the finite set of rays in $W$ and is attained; the terms of a rank decomposition are taken as unit vectors; $k'\ge1$ because $v\ne0$; part (2) is for every $n\ge1$ and $k\ge1$.
  - Status set to refereed.
