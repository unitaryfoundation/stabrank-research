---
id: S4568
aliases: [S4568]
kind: theorem
title: General position exists for s up to 2^(n/15), so the chain with sunflowers wrapping around n bits has B linear in s - not an obstruction at sqrt(s)
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S4567]
assumes: []
concludes: []
related: [S4457, S4451, S4452]
proofs: [attacks/round40-conditioning/M03-note.md]
referees: [attacks/round40-conditioning/referee-U07.md]
superseded_by:
tags: [test-family, chain, sunflower, general-position, round40]
lean:
statement_sha: 41637f97df6bf063
---

## Statement

With $\mathrm{GP}(S,D)$ as in S4567: for $S\subseteq\{0,1\}^m$ with $|S|=s$, $D\ge1$ and $n\ge6D+2\log_2s+\log_2D+3$, independent uniform forms $a_i,b_i$ satisfy $\mathrm{GP}(S,D)$ with probability at least $\frac34$. Consequently, let $L,q\ge1$, $s=1+L(q+1)$, $D=\lceil\log_2(3s(q+3))\rceil$, and $n\ge6D+2\log_2s+\log_2D+3$. Then there are rank-$2$ phases $\pi_k$, $\pi_{k,l}$ on $\mathbb F_2^n$ such that, with $w_k=\pi_1\cdots\pi_k$, $w_0=1$, the list $\{w_k\}_{0\le k\le L}\cup\{w_k\pi_{k,l}\}_{1\le k\le L,\,l\le q}$ has $\lambda_{\min}\ge\frac1{2(q+3)}$ and $s\le\mathcal B\le6s-4$.

## Description

This decides the test family of round 39 (`attacks/round39-fullsupport/L01-report.md`). The hypothesis on $n$ is logarithmic in $s$, so $L\gg n$ is allowed, with $s$ up to about $2^{n/15}$ for large $n$. The forms span $\mathbb F_2^n$ many times over and no pair of blocks need be independent, yet $\mathcal B$ is linear in $s$ and $\lambda_{\min}$ polynomial. So this family is not an obstruction at $\sqrt s$. Independence supplies the model, decay the tail, and cycles longer than $D$ fall in the tail. It has the same Gram matrix up to $2^{-D}$ as the configuration of S4457.

Proof of the first claim. For $d\le D$ dependence has probability below $2^{2D-n}$. For $d>D$ reveal the last $D$ pairs on top of the sum $A_0$ of the others. If $\mathrm{rk}A_0\ge4D$, rank stays at least $2D$. Otherwise each pair raises the rank by $2$ unless it is dependent modulo the row space, of dimension below $6D$, which has probability at most $2^{6D+2-n}$. Union over at most $s^2/2$ pairs. The second claim is S4567 for the caterpillar, $\Delta=q+2$, $\theta\le\frac12$.

## Evidence

`attacks/round40-conditioning/M03-note.md`, Section 5, Proposition 5.4, Corollary 5.5.

## History

- 2026-10-31 created in round 40 by agent M03.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U07.md`): Correct. Union bound rechecked term by term: the exponent $6D+2\log_2s+\log_2D+3$ is exact. Rank growth by Darboux. Caterpillar: $\Delta\le q+2$, $\theta\le\frac12$. Rank $2$ follows from GP at $d=1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
