---
id: S4555
aliases: [S4555]
kind: theorem
title: A chain of quadratic phases connected at overlap 1/2 in which no Pauli fixes more than 8/9 (n + 1 + log2 t) + 1 terms, for t up to 2^(n-4)
status: refereed
priority: normal
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001]
assumes: []
concludes: []
related: [S2300, S4455, S4457, S4461, S4554]
proofs: [attacks/round40-conditioning/M02-note.md]
referees: [attacks/round40-conditioning/referee-U04.md]
superseded_by:
tags: [barrier, clustering, full-support, random-construction, round40]
lean:
statement_sha: 5ebfb1d704b61d03
---

## Statement

Let $n\ge5$ and $2\le t\le2^{n-4}$. There are real quadratic phases $\psi_0=1,\psi_1,\dots,\psi_{t-1}$ on $\mathbb F_2^n$ with $\mathbb E_x\psi_i\psi_{i+1}=\frac12$ for all $i$ such that every signed Pauli $g\ne I$ fixes at most $1+\frac89(n+1+\log_2t)$ of the stabilizer states $2^{-n/2}\sum_x\psi_i(x)|x\rangle$.

## Description

The list is one connected cluster at the cheapest overlap, yet no single Pauli is popular: blocks stay of order $n$ for every $t$ up to $2^{n-4}$. So no dichotomy that reads pairwise overlaps only can output a single Pauli fixing more than $O(n+\log t)$ terms. The lower bound is $n/2$: $X^a$ with $a$ orthogonal to the first vectors fixes about $n/2$ phases. The span need not contain a vector of large extent, so a dichotomy that uses large extent is not excluded. The bound is for one Pauli in the original list; it does not bound a coset, see S4554.

Proof: $\psi_i=(-1)^{q_i}$ with $q_i=\sum_{l\le i}(\alpha_l\cdot x)(\beta_l\cdot x)$, $\alpha_l,\beta_l$ uniform. A Pauli with $X$-part $a\ne0$ and $Z$-part $b$ fixing $\psi_i$ needs $B_ia=b$. For fixed $a$, $B_ia$ is a walk with increments $\theta_l=(\beta_l\cdot a)\alpha_l+(\alpha_l\cdot a)\beta_l$, whose characters are $1$ on $\{0,a\}$ and $\frac14$ elsewhere. So a return after $m$ steps has probability at most $2^{1-n}+4^{-m}$, and the chance of $q$ equal values is at most $t(\frac{11}{24})^{q-1}$. Union over $a$.

## Evidence

`attacks/round40-conditioning/M02-note.md`, Section 6, Theorem 6.1.

## History

- 2026-10-31 created in round 40 by agent M02.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U04.md`): Correct. Characters $1$ on $\{0,a\}$ and $\frac14$ otherwise, $N_m$, the gap sum, $\frac{11}{24}$, $2^{9/8}=2.18102<\frac{24}{11}=2.18182$, and the choice of $q$ all recomputed. No cited card is needed. |
