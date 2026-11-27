---
id: S0835
aliases: [S0835]
kind: proposition
title: the d-fold slice closure of the coordinate sieve pair lies in P_d + (-1)^q P_d, which holds 1_{q=1} integrally once d >= 2 ceil(r/2)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0822]
related: [S0373, S0563, S0824]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [relaxed, slice, sieve, round29]
statement_sha: 0f2091b8df9e1c30
---

## Statement

Let $q=\sum_{j\le r}x_{2j-1}x_{2j}$ on $\mathbb F_2^{2r}$, $V=\mathrm{span}(\mathbf 1,(-1)^q)$, $\mathcal P_d$ the multilinear polynomials of degree $\le d$, and $\mathrm{Sl}^d(V)$ the $d$-fold closure of $V$ under restricting rays to coordinate hyperplanes $\{x_i=c\}$. Then $\mathrm{Sl}^d(V)\subseteq W_d:=\mathcal P_d+(-1)^q\mathcal P_d$, and $\mathbf 1_{\{q=1\}}\in L_S(W_d)$ whenever $d\ge2\lceil r/2\rceil$.

## Description

Induction on $d$ for the inclusion; for depth $0$, split $q=q_a+q_b$ into two halves of the pairs, use $\mathbf 1_{q=1}=-(-1)^q\mathbf 1_{q_a=1}+\mathbf 1_{q_b=1}$ and ladder each half ([[S0822]]): all states have multilinear degree $\le2\lceil r/2\rceil$. So the containing space $W_d$ reaches depth $0$ at codimension about $n/2$ (dimension $\le2\binom{2r}{\le d}$, exponential), where the ladder needs $r+1$ states. Only sufficiency is proved: whether $\mathrm{Sl}^d(V)$ or $W_d$ already gives $\mathbf 1_{q=1}$ depth $<2$ for $d=O(1)$ is open (route file Question B1.2), and the Statement says nothing about $L_S(\mathrm{Sl}^d(V))$ itself.

## Evidence

`attacks/round29-depth/11-enlargement.md` Proposition B1.1.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 refereed Correct after fixes by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 10): Statement re-derived. Title (old: "... and reaches depth 0 only for d about r (exponential dimension)") and Description ("needs codimension about $n/2$") overclaimed necessity, which is open (Question B1.2); both corrected. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
