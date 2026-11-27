---
id: S0313
aliases: [S0313]
kind: theorem
title: c*_k0 = 0 forces c*_k = 0 for all k >= k0; rho = lim (-log2 c*_k)/k exists in [1.6617, infinity] and is the supremum
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309, S0310, S0334, S0312]
related: [S0338]
proofs: [writeup/series/06g_layer_constants_more.tex, attacks/dicke-program/proofs/strengthenings.tex]
referees: [attacks/round36-referee/referee-N70.md]
superseded_by:
tags: [Dicke, layer-constant]
statement_sha: a8e4329440722be2
---

## Statement

(1) If $c^*_{k_0}=0$ then $c^*_k=0$ for every $k\ge k_0$; so $\{k\ge1:c^*_k>0\}$ is either all of $\{1,2,\dots\}$ or an initial segment $\{1,\dots,K\}$ with $K\ge1$. (2) The limit $\rho=\lim_{k\to\infty}(-\log_2c^*_k)/k$ exists in $[\vartheta,\infty]$ with $\vartheta=1.6617\ldots$ and equals $\sup_{k\ge1}(-\log_2c^*_k)/k$. If $c^*_k=0$ for some $k$ then $\rho=\infty$.

## Description

Note 6g, Theorem 1. (1) is submultiplicativity with $c^*_1=1/2>0$ ([[S0310]], [[S0312]]), so positivity is a single threshold in the weight: a superquadratic bound at any layer $k\ge2$ is equivalent to one at $k=2$ as far as positivity goes. (2) is Fekete on $-\log_2c^*_k$ with the floor from [[S0334]]. Whether $\rho<\infty$ when every $c^*_k>0$ is open (Problem 5 of the note): no lower bound of the form $c^*_k\ge2^{-Ck}$ is known, the linear bound giving only $c^*_k\ge0$. The source's "finite iff all $c^*_k>0$" is weakened here to the proved direction.

## Evidence

`writeup/series/06g_layer_constants_more.tex` (Theorem 1, Problem 5); source `attacks/dicke-program/proofs/strengthenings.tex`.

## History

- 2026-10-02 card created from Note 6g of the Dicke series.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N70.md`): Minor. Fekete and the product inequality prove it. The proof never gives $c^*_1>0$ for $K\ge1$ (S0312, unlisted). The decimal $1.6617$ is rounded up: the proved floor is $1.66166\ldots$. |
- 2026-10-31 Per attacks/round36-referee/referee-N70.md, $c^*_1=1/2>0$ from S0312 is what makes $K\ge1$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
