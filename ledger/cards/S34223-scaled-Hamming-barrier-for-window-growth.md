---
id: S34223
aliases: [S34223]
kind: proposition
title: scope of the scaled Hamming barrier for W_eps - it blocks W_eps exactly when the fed-in floors have a slow four-step window, e.g. smooth floors c j^2 with eps/10 < c < eps/8
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S33801, S33951, S34100, S34101, S34105]
assumes: []
concludes: []
related: [S34104, S34220, S34221]
proofs: [attacks/round52-first-rungs/51-referee-46.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, barrier, Hamming-code]
lean:
statement_sha: 5dc2cdb5d9e1c436
---

## Statement

Let $n=2^k-1\ge15$, $m=n-1$, $\epsilon>0$, and let $F:\{0,\dots,m\}\to\mathbb R_{\ge0}$ be nondecreasing (hypothetical values of $\chi(D^j_3)$, $j\le m$). For $W\ge n-2$ let $\bar T_W$ be the uniform system of total weight $W$ on the relabelings of the odd Hamming term ([[S33951]]).
(a) Every system of weight $W$ that obeys the restriction floor $W\ge F(m)$ has $W\ge F(m-4)+\epsilon m$ unless $F(m)-F(m-4)<\epsilon m$.
(b) If $F(m)\ge n-2$, $F(m)-F(m-4)<\epsilon m$ and $\frac{2F(m)}{n+1}\le\min\{\epsilon m,\,F(m)-F(m-3)\}$, then $\bar T_{F(m)}$ covers every weight-3 point with weight $\ge1$, has weight $F(m)\ge F(m+1-|J|)$ on every subcube $\{x_J=\beta\}$ with $1\le|J|\le\frac{n-3}2$, has weight $0$ on every class $\{Q\pi(s_H)=\lambda\pi(s_H)\}$ with $Q$ of odd $X$-weight, of $X$-weight $2$, or $Q=\pm Z^S$ with $1\le|S|\le5$, has weight $\le\min\{\epsilon m,F(m)-F(m-3)\}$ on every class of $X$-weight $\ge4$, and has total weight $F(m)<F(m-4)+\epsilon m$.
(c) For $F(j)=cj^2$ with $\frac\epsilon{10}<c<\frac\epsilon8$ the hypotheses of (b) hold for all large $m$, and $F(j)-F(j-5)\ge\epsilon(j-1)$ for all $j\ge\frac{25c-\epsilon}{10c-\epsilon}$.

## Description

Scope fix (referee line 51) for the barrier reading of [[S34105]] and of route file 46, Section 1.4, which say the scaled system blocks TD$^\star$ ([[S34104]]) "and its window form" in "the same smooth scenarios as [[S33951]]" ($c<\frac\epsilon2$). For TD$^\star$ that is right. For the window form [[S34220]] at $n=m+1$, which asks $|T|\ge F(m-4)+\epsilon m$, it overreaches: by (a) the one-coordinate restriction floor already proves the step whenever $F(m)-F(m-4)\ge\epsilon m$ (smooth: $c\ge\frac\epsilon8$), so there is nothing to block. By (b) and (c) the barrier does hold in the window $\frac\epsilon{10}<c<\frac\epsilon8$, where the floors are consistent with W$_\epsilon$ at all earlier steps; so an inductive proof of W$_\epsilon$ from covering, restriction, slice and all sharing constraints (including the anchored floor of [[S34100]] and the odd-parity floor of [[S34101]](b)) is still impossible, and W$_\epsilon$ needs a junk argument.

Proof. (a) is arithmetic. (b): covering weight $\frac W{n-2}$ and survival of every subcube of codimension $\le\frac{n-3}2$ ($\ge6$ here) are [[S33951]]; the zero classes are [[S33951]] and [[S34105]]; the $X$-weight-$\ge4$ bound $\frac{2W}{n+1}$ is [[S33951]]; the floors $F(m+1-|J|)\le F(m)$ by monotonicity. (c): $F(m)-F(m-4)=c(8m-16)<\epsilon m$ iff $8c<\epsilon$ (large $m$); $\frac{2cm^2}{m+2}\le\min\{\epsilon m,c(6m-9)\}$ for large $m$ as $2c<\epsilon$; $F(j)-F(j-5)=c(10j-25)$.

## Evidence

`attacks/round52-first-rungs/51-referee-46.md`, Section 1.4.

## History

- 2026-11-22 created in round 52 by referee line 51 (scope fix for S34105 and line 46 Section 1.4).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
