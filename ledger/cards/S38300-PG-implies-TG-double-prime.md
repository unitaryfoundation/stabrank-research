---
id: S38300
aliases: [S38300]
kind: theorem
title: reduction - the polynomial-gain law PG (S38299) implies TG'' (S38297) with delta = c and the same eps, theta
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: [S38299]
concludes: [S38297]
related: [S38298, S38190, S38296]
proofs: [attacks/round58-tower-growth/02-tower-across-heights.md]
referees: [attacks/round58-tower-growth/07-referee-02.md]
superseded_by:
tags: [W-state, tower, reduction, cross-height]
lean:
statement_sha: 507f27eba122b458
---

## Statement

[[S38299]] implies [[S38297]].

## Description

Proof. Take $\epsilon,\theta,c,m_0$ from [[S38299]] and set $\delta=c$, $\ell=\lceil m^\theta\rceil$, $s=\lceil\frac{3\log_2m}{\log_2(1+c)}\rceil$, $M=m^{2+\epsilon}$. Enlarge $m_0$ so that $\ell(s+1)\le\lceil m^\theta\rceil\log_2^2m$ for $m\ge m_0$ (true for large $m$ since $s+1=O(\log m)$). For $1\le j\le\ell s$ the heights $j,j+1,\dots,j+\ell-1$ are all $\le\ell(s+1)$, so [[S38299]] applies at each, and by induction with $\min\{(1+x)\min\{A,M\},M\}=\min\{(1+x)A,M\}$:
$$\chi(W_m^{\otimes(j+\ell)})\ \ge\ \min\{(1+cm^{-\theta})^{\ell}\chi(W_m^{\otimes j}),\,M\}\ \ge\ \min\{(1+c)\chi(W_m^{\otimes j}),\,M\},$$
using $(1+x)^\ell\ge1+\ell x$ and $\ell\ge m^\theta$. This is [[S38297]] with $\delta=c$. With [[S38298]], [[S38299]] implies [[S0023]].

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §2.

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/07-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
