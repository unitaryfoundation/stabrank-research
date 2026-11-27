---
id: S1350
aliases: [S1350]
kind: question
title: exact chi and e_min of the MOD_3 indicator for n <= 8 - does the forced depth grow with n
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S1340]
related: [S1346, S1348, S1347, S0182, S0346]
proofs: []
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [question, computation, exact, targets, MOD3, round29]
lean:
statement_sha: 89a446c3a4abf4ba
---

## Statement

Compute $\chi(t_{3,0})$ and $e^{\min}(t_{3,0})$ (minimum over rank-attaining decompositions) for $4\le n\le8$. Known: $\chi(t_{3,0})\le3$ for $n=4,5,6$ (sum of the layer ranks, with $\mathbf 1_{\{0,\mathbf 1\}}$ a single stabilizer state at $n=6$), and $\rho_2(t_{3,0})=3,4,4$ at $n=4,5,6$ ([[S1347]]), so at $n=5,6$ every rank-attaining decomposition with $\chi\le3$ has depth $\ge2$ by S0346 item 1.

## Description

The single most useful next computation of route 37: [[S1346]] says that small decompositions of $t_{3,0}$ must have depth growing like $\log_2n$, and [[S1348]] asks whether they can be forced to be shallower than that. Ground truth at small $n$ would show whether optimal decompositions of $t_{3,0}$ sit at depth $2$ (like the sieve, [[S0182]], and the exact Dicke cells, S0346), or climb. Tools: the support enumeration of `scripts/r28_02_exact_support.py` ($n\le7$) and `scripts/r26_04_amax.py` for $L_V/L_S(V)$ once a span is found; $t_{3,0}$ is $S_n$-invariant, so the symmetric-span machinery of round 15 bounds candidate supports. Note: up to $n=8$ the support of $t_{3,0}$ is the union of the layers $0,3,6$, so these are Dicke-like instances; the Smolensky regime starts only around $n\approx(3/c_0)^2$, out of exact reach. Expected outcome is therefore a depth profile, not an asymptotic test.

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` sections 3 (c') and 4.

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 checked by round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1350): the "Known" clause holds ($\chi(t_{3,0})\le1+\chi(D^n_3)=3$ at $n=4,5,6$, with $\{0,\mathbf 1\}$ a $1$-flat at $n=6$; $\rho_2=3,4,4$ re-derived independently; S0346 item 1 applies to every $0/1$ target). Question, status stays `stated`.
- 2026-10-10 round 29 route 41 (referee route 43): answered for $n\le6$ by [[S1429]] ($\chi(t_{3,0})=1,3,3,3$ for $n=3..6$, $e^{\min}=0,2,2$ for $n=4,5,6$, $197$ optimal decompositions at $n=4$, unique at $n=5,6$: a smaller layer plus a sieve pair, depth $2$); $n=7,8$ partially ($4\le\chi(t^{(7)}_{3,0})\le7$). Stays `stated` for $n\ge7$.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
