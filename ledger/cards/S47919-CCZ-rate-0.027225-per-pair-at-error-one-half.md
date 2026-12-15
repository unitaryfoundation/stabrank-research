---
id: S47919
aliases: [S47919]
kind: theorem
title: "Approximate CCZ rank at error 1/2 - liminf of log chi_(1/2)(CCZ^(2k)) / k exceeds 0.027225"
status: refereed
priority: normal
date: 2026-12-15
round: attacks/auto-S47913-arxiv-rates
uses: [S0001, S0040, S47915, S47917, S47918]
assumes: []
concludes: []
related: [S47906, S47912, S47921, S47910]
proofs: [attacks/auto-S47913-arxiv-rates/README.md, attacks/auto-S47913-arxiv-rates/manuscript-2026-12-14.tex]
referees: [attacks/auto-S47913-arxiv-rates/referees.md#03-referee-s47919, attacks/auto-S47913-arxiv-rates/referees.md#04-referee-s47919]
superseded_by:
tags: [approximate-rank, asymptotic-spectrum, lower-bound, CCZ, planar-stability, exponent, unchecked-import]
statement_sha: 47a693f2003eab1f
---

## Statement

Let $c_n=(CCZ|{+}{+}{+}\rangle)^{\otimes n}$ and let $\chi_{1/2}$ be the approximate stabilizer rank at Euclidean error $\frac12$ ([[S0040]]). With the notation $y_t,W_t,L_x(t),\lambda,C_x(u)$ of [[S47918]], for all $0<x,u,b<1$ and $0<\rho<1$ with $\lambda<1$ and $\rho<C_x(u)$,
$$\liminf_{k\to\infty}\frac{\log_2\chi_{1/2}(c_{2k})}k\ \ge\ \frac{(1-b)\,\rho/2-2L_x(b)}{1+b}.$$
At $(x,u,b,\rho)=(0.61767,\ 0.85672,\ 0.57331,\ 0.21507)$ the hypotheses hold and the right side exceeds $0.027225$. Hence
$$\liminf_{k\to\infty}\frac{\log_2\chi_{1/2}(c_{2k})}k\ >\ 0.027225 .$$

## Description

The CCZ bound at a constant error, per pair of CCZ states: about $0.0136$ per CCZ state. [[S47906]] has the larger rate $0.0582$ per CCZ state, but only at error $o(2^{-0.10175k}/k)$; reaching a constant error from there cost a factor of about $43$ through the error reduction [[S47910]]. Here the constant error is handled inside the reconstruction [[S47917]], and the cost is the factor $\frac12$ on $\rho$.

Proof. A random linear map gives, for every $k$, a code $D$ of dimension $r=\lfloor\rho k\rfloor$ satisfying the condition of [[S47918]]. Take $f$ of rank $R_k=\chi_{1/2}(c_{2k})$ within $\frac12$ of $c_{2k}$ and a sector with at most $2^{2k-r}$ labels ([[S47915]] (b)). [[S47917]] with $J=4k$ gives $W$ with $N=4kR_k$ terms, $\|W\|_{op}\le1$, error tending to $0$, and $2k-\ell\ge\rho k/2-2\log_2(k+1)-6$. [[S47918]] then gives the bound.

What it rests on. [[S47912]], through [[S47918]]. The parameters were found by the authors' search; the card claims only the two inequalities at the stated point.

## Evidence

`attacks/auto-S47913-arxiv-rates/README.md`, Section 6. Manuscript, Section 5.1, equation (10). The numbers are computed with 60 decimal digits in `attacks/auto-S47913-arxiv-rates/verify_rates.py`, part 1 (log: `attacks/auto-S47913-arxiv-rates/verify_rates.log`): $\lambda=0.7055994\ldots$, $C_x(u)=0.2150771962\ldots>0.215077>\rho$, and the right side is $0.0272252855\ldots$; the margins are $1.96\cdot10^{-7}$ and $2.86\cdot10^{-7}$.

## History

- 2026-12-15 carded from the arXiv version (arXiv:2612.22763). The general inequality is stated with the hypothesis $\rho<1$, which the capacity condition implies.
- 2026-12-15 refereed twice by fresh-context referees, both Correct (`attacks/auto-S47913-arxiv-rates/referees.md#03-referee-s47919`, `attacks/auto-S47913-arxiv-rates/referees.md#04-referee-s47919`), as an implication from the cited cards. Both checked the random-code argument with injectivity, the hypotheses of [[S47917]] and [[S47918]], and the bound on $2k-\ell$. Both recomputed the numbers independently of the round's script, one with interval arithmetic and outward-rounded rational arithmetic: $\lambda=0.7055994111\ldots$, $C_x(u)=0.2150771962110\ldots$, right side $0.0272252855197\ldots$, with the margins $1.962\cdot10^{-7}$ and $2.855\cdot10^{-7}$. Remark: the margin of $\rho$ below $C_x(u)$ is $7.2\cdot10^{-6}$.
