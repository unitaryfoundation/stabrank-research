---
id: S45780
aliases: [S45780]
kind: theorem
title: doubling gives many 3-balanced sets of linear size - S u (S+t) with S 2-balanced, so RM(3,n)-perp has at least 2^(nw - n(n-1)/2 - O(w log w)) codewords of weight 2w once w >= 5n+5
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45540-doubling
uses: []
related: [S45540, S45781, S45782, S45543, S45544]
proofs: [attacks/auto-S45540-doubling/README.md#01-doubling]
referees: [attacks/auto-S45540-doubling/referees.md#s45780]
superseded_by:
tags: [reed-muller, coding-theory, phase-state]
lean:
statement_sha: 424bc94451760f67
---

## Statement

Call $S\subseteq\mathbb F_2^n$ *3-balanced* if $\sum_{x\in S}f(x)=0$ for every $f:\mathbb F_2^n\to\mathbb F_2$ of degree at most $3$, and let $N_W(n)$ be the number of 3-balanced sets of size $W$. For every $n\ge1$ and every even $w$ with $5n+5\le w\le2^{n/2-1}$,
$$N_{2w}(n)\ \ge\ \frac{2^{\,nw-n(n-1)/2-2}}{w!\cdot2w\cdot2^{w}}.$$

## Description

**Proof** (`README.md#01-doubling`, Lemmas A–C and Theorem 1).
- **Fourier count.** The number of $m$-tuples whose degree-$\le2$ evaluations sum to zero is $2^{-D_2}\sum_{f\in\mathrm{RM}(2,n)}B(f)^m$, with $D_2=\binom n{\le2}$ and $B(f)=\sum_x(-1)^{f(x)}$. The constants give at least $2^{1+nm-D_2}$ for even $m$. By Dickson's theorem the other terms add at most $2^{nm-1-D_2}$ once $m\ge5n+3$.
- **Sets.** Subtracting the tuples with a repeated entry leaves at least $2^{nw-D_2}/w!$ 2-balanced $w$-sets.
- **Doubling.** If $S$ is 2-balanced and $t\notin S+S$, then $S\cup(S+t)$ is a disjoint union and 3-balanced, since $D_tf$ has degree $\le2$. Each image comes from at most $2w\cdot2^w$ pairs $(S,t)$.

**Consequence.** At $W=2w\approx Kn$ (integer $K\ge12$) the count is at least $2^{(1/2-1/(2K)-o(1))Wn}$. This refutes NW ([[S45540]]) as stated; see [[S45781]].

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent D (claim S45540, PR 175, run 33).
- 2026-12-03 refereed by a fresh-context referee (`referees.md`, section 03): Correct. Status refereed.
