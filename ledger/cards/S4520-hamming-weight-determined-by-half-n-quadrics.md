---
id: S4520
aliases: [S4520]
kind: theorem
title: Hamming weight on F_2^n is a function of floor(n/2)+1 quadrics, exactly (n+1)/2 for odd n
status: refereed
priority: high
date: 2026-10-31
round: attacks/round39-fullsupport
uses: []
assumes: []
concludes: []
related: [S4481, S4525, S4526]
proofs: [attacks/round39-fullsupport/L08-note.md]
referees: [attacks/round39-fullsupport/referee-T15.md]
superseded_by:
tags: [construction, quadrics, weight, full-support, round39]
lean:
statement_sha: 8fe9ce0779625832
---

## Statement

Call a polynomial map $\mathbb F_2^n\to\mathbb F_2$ of degree at most $2$ a quadric, and let $r(n)$ be the least $r$ such that there are quadrics $q_1,\dots,q_r$ on $\mathbb F_2^n$ with $|x|$ a function of $(q_1(x),\dots,q_r(x))$. Then $\lceil n/2\rceil\le r(n)\le\lfloor n/2\rfloor+1$ for all $n\ge1$. In particular $r(n)=(n+1)/2$ for odd $n$.

## Description

Integer identity on a triple: $|y|=\pi(y)+2\theta(y)$ with $\pi=y_1+y_2+y_3$ and $\theta=e_2(y)$ mod 2. With $p\le m$ triples and $m-p$ singletons on $n=m+2p$ coordinates, $|x|=|\Pi(x)|+2\sum_j\theta_j(x)$ with $\Pi:\mathbb F_2^n\to\mathbb F_2^m$ linear. So $r(m+2p)\le p+r(m)$, and induction from $r(1)=1$ gives the upper bound. Lower bound: the fibre of $0$ is a point, so Chevalley-Warning applies. Example $n=7$: $\theta(x_1,x_2,x_3)$, $\theta(x_4,x_5,x_6)$ and the two weight bits of $(x_1+x_2+x_3,\,x_4+x_5+x_6,\,x_7)$.

## Evidence

`attacks/round39-fullsupport/L08-note.md`, Lemmas 1.2, 1.3, Theorem 1.4, Proposition 1.6.

## History

- 2026-10-31 created in round 39 by agent L08.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T15.md`): Correct. Triple identity and (1.1) checked; induction base $n=3,5$ and $m,p$ ranges recomputed; even $n$ by restriction; lower bound is Chevalley-Warning on the fibre of $0$ with normalised quadrics. |
- 2026-10-31 Round 39 line report, with what failed and why: `attacks/round39-fullsupport/L08-report.md`.
