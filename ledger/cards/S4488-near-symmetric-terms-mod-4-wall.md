---
id: S4488
aliases: [S4488]
kind: proposition
title: mod 4 wall for near-symmetric terms - if every term of a decomposition of a layer has a twin set of co-size at most a then a >= floor((n - (k mod 4))/4); tight at k = 0
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S4480, S4481]
proofs: [attacks/round39-fullsupport/L04-note.md]
referees: [attacks/round39-fullsupport/referee-T08.md]
superseded_by:
tags: [full-support, symmetric, mod-4, polynomial-method, round39]
lean:
statement_sha: fbe40caafd73c6d6
---

## Statement

For a phase $\phi$ on $\mathbb F_2^n$ call $P\subseteq[n]$ a twin set if $\phi\circ(a\,b)=\phi$ for all $a,b\in P$. Let $f=\sum_jc_j\phi_j$ with each $\phi_j$ having a twin set $P_j$, $|[n]\setminus P_j|\le a$. Then for each residue $r$ mod 4, $f$ agrees on $\{x:|x|\equiv r\bmod4\}$ with a polynomial of degree at most $a$. If $f=\mathbf 1^n_k$ with $0\le k\le n$ and $r_0\in\{0,1,2,3\}$ with $r_0\equiv k$ mod 4, then $a\ge\lfloor(n-r_0)/4\rfloor$. For $k=0$ this is attained: $\delta_0$ has a decomposition with $a=\lfloor n/4\rfloor$.

## Description

A phase with twin set $P$ and $C=[n]\setminus P$ is a function of $x_C$ and $|x_P|$ mod 4. On a residue class of $|x|$ mod 4 it is a function of $x_C$ alone. Minsky-Papert symmetrisation of the polynomial for $\mathbf 1^n_k$ gives a univariate polynomial of degree at most $a$, equal to 1 at $k$ and 0 at the other $\lfloor(n-r_0)/4\rfloor$ weights congruent to $k$.

Tightness: $\delta_0=\mathbf 1[|x|\equiv0\bmod4]\prod_{t=1}^m(1-|x|/(4t))$ with $m=\lfloor n/4\rfloor$, expanded in phases $i^{t|x|}(-1)^{v\cdot x}$, $|\mathrm{supp}\,v|\le m$.

So every decomposition of a layer has a term whose largest twin set has at most $n-\lfloor(n-3)/4\rfloor$ elements. This is the mod 4 wall of round 15 for full-support states. The decompositions of [[S4481]] pass it by splitting into triples.

Checks: $n=4$, $k=0$: $a=1$, with $\delta_0=\mathbf 1[|x|\equiv0\bmod4](1-x_1)$. $n=3$, $k=1$: $a=0$.

## Evidence

`attacks/round39-fullsupport/L04-note.md`, Section 8.

## History

- 2026-10-31 created in round 39 by agent L04.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T08.md`): Minor. Every clause proved for $0\le k\le n$, including the tight $k=0$ construction. The sealed text omits this range and $\mathbf 1^n_k=0$ outside it; read "layer" as in the title. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
