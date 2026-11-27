---
id: S1765
aliases: [S1765]
kind: question
title: is every rank-attaining span of every union of layers of depth <= 2, and does e_min(t_S) = 2 force a unique (hence S_n-invariant) rank-attaining span
status: stated
priority: parked
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0100]
related: [S0727, S0925, S1761, S1762, S1763, S1764, S1766, S1767, S1768, S1669, S0371, S0726, S1180]
proofs: []
referees: []
superseded_by:
tags: [question, 2-adic, exchange, symmetric-target, Dicke, ground-truth]
statement_sha: ffae2ef79e16e13c
---

## Statement

Let $t_S=\sum_{j\in S}\mathbf 1_{\Lambda_j}$ on $\mathbb F_2^n$. (a) Is $e^{\min}(V,t_S)\le2$ for every rank-attaining span $V$ of $t_S$, for all $n$ and $S$? (b) Is $e^{\min}(t_S)\in\{0,2\}$ always? (c) If $e^{\min}(t_S)>0$, does $t_S$ have exactly one rank-attaining span (which is then $S_n$-invariant)?

## Description

(a) is the union-of-layers form of [[S0727]], strengthened to all rank-attaining spans; a yes gives [[S0925]] with $C=2$ on this family (sharp at $\chi=2$). Evidence: all 243 targets with complete lists ($n=4$: 31, $n=5$: 51, $n=6$: 55, $n=7$: 54, $n=8$: 52, all with $\chi\le3$; [[S1761]], [[S1764]], [[S1766]], [[S1767]]) satisfy (a), (b) and (c); every span ever found for a union of layers (complete lists, Type-P lists at $\chi=4$, witnesses) has depth $0$ or $2$; the exact $\chi=4$ cells with a depth-0 witness satisfy (b). The deep cells (6, 20, 30, 36, 36 at $n=4..8$) all have a single span, mostly a unique decomposition (a mod-4 sieve pair plus point/GHZ terms); 2, 4, 4 cells at $n=6,7,8$ have 15 decompositions in one 7-ray span; every deep cell has a 4-periodic interior ($j\in S\iff j+4\in S$ for $1\le j<j+4\le n-1$), i.e. lies in the 6-dimensional span of the 18 symmetric stabilizer states, and the deep spans found are spans of symmetric states (depth $\le2$ by [[S1669]]). The 6, 12, 12 $\chi=4$ cells at $n=6,7,8$ with only depth-2 witnesses are also periodic, and the witnesses inspected are symmetric decompositions (e.g. $t^{(6)}_{\{1,2,3,5\}}=\mathbf 1_O+\frac12(\mathbf 1_E-(-1)^{e_2}\mathbf 1_E)-\delta_{\mathbf 1}$). Partial proofs: (a) holds whenever $t_S$ has fewer than $n$ optimal decompositions and $\chi<n$ ([[S1763]], via [[S1762]]); a unique rank-attaining span is $S_n$-invariant (the action argument of [[S1762]] applied to spans). The periodic family is conjecturally settled for $n\ge7$ by [[S1768]]; the question is really about non-periodic $S$. Not covered: targets with many decompositions and $\chi\ge4$ at $n\ge6$, in particular $D^7_2$ (a 5-term decomposition would have depth $\ge3$, [[S1180]]), which would answer (a) and (b) negatively.

## Evidence

- `attacks/round30-structure/08-symmetric-01-targets.md` Sections 4 and 5.

## History

- 2026-10-10 created in round 30 by route 08.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
