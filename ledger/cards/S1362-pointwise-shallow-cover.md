---
id: S1362
aliases: [S1362]
kind: lemma
title: pointwise shallow cover - every support point of a 0/1 target lies on a piece with |b| >= 1/mu(y); dyadic pieces there have depth <= 2 log2 mu(y)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0100, S1361]
assumes: []
concludes: []
related: [S0144, S0620, S1121]
proofs: [attacks/round29-depth/38-hybrid-archimedean.md]
referees: [attacks/round29-depth/39-referee-38.md]
superseded_by:
tags: [exact, archimedean, 2-adic, round29]
lean:
statement_sha: 3e18004d133c5db7
---

## Statement

Let $t\in\{0,1\}^{\mathbb F_2^n}$ and $t=\sum_lb_l\tau_l\mathbf 1_{A_l}$ an exact decomposition. For $y$ with $t(y)=1$ let $\mu(y)=\#\{l:y\in A_l\}$. Then $\sum_{l:\,y\in A_l}|b_l|\ge1$, so some $l$ with $y\in A_l$ has $|b_l|\ge1/\mu(y)$ and $-v_{1+i}(b_l)\le2\log_2\mu(y)+\log_2\mathrm{Odd}(b_l)$ ($\mathrm{Odd}$ as in [[S1361]]); if that $b_l$ lies in $\mu_4(1+i)^{\mathbb Z}$, its depth is $\le2\log_2\mu(y)$. Moreover, if all $b_l$ lie in $\mu_4(1+i)^{\mathbb Z}$ and $t=\mathbf 1_{\Lambda_k}$, then for every $T\ge0$
$$\binom nk\ \le\ \sum_{l:\,\delta_l\le T}|b_l|\,|A_l\cap\Lambda_k|\ +\ 2^{-T/2}\sum_{l:\,\delta_l>T}D_k(d_l),\qquad \delta_l=\max(0,-v_{1+i}(b_l)).$$

## Description

Triangle inequality at $y$, the product formula, and $|A\cap\Lambda_k|\le D_k(\dim A)$ (the monomials $x^{\mathrm{supp}\,y}$, $y\in A\cap\Lambda_k$, restrict to the point indicators on $A\cap\Lambda_k$ and lie in the $D_k(\dim A)$-dimensional space of degree-$\le k$ functions on $A$). Archimedean information bounds the depth of *some* piece through each point (a minimum); [[S0620]] and [[S1121]] force the depth of the *worst* pieces (a maximum, an energy). They do not meet: in a dyadic decomposition deep pieces are archimedean $2^{-\delta/2}$-corrections, as in the two-strand chains and sieve pairs. Nothing bounds the number of deep pieces.

## Evidence

`attacks/round29-depth/38-hybrid-archimedean.md` Proposition 3.2 and the paragraph after it.

## History

- 2026-10-10 created in round 29 by route 38.
- 2026-10-10 refereed Correct by round 29 route 39 (`attacks/round29-depth/39-referee-38.md` §S1362: triangle inequality, product formula, and $|A\cap\Lambda_k|\le D_k(\dim A)$ via the identity evaluation matrix of the monomials $x^{\mathrm{supp}\,y}$ re-derived). S0004 added to `uses` ($\Lambda_k$). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
