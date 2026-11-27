---
id: S1485
aliases: [S1485]
kind: question
title: full-support granularity - does a 0/1 vector with an r-term full-support decomposition have one of depth O(log r)
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1481, S4200]
related: [S1482, S0925, S1423]
proofs: []
referees: [attacks/round29-depth/45-referee-44.md]
superseded_by:
tags: [question, depth, full-support, granularity, round29]
lean:
statement_sha: 865d8ccc4541d624
---

## Statement

Is there $C$ such that every $f:\mathbb F_2^n\to\{0,1\}$ that is a linear combination of $r$ full-support stabilizer states $i^{\ell(x)}(-1)^{q(x)}$ is also a $\mathbb Q(i)$-combination of at most $r$ full-support stabilizer states with depth $D\le C\log_2(r+1)$?

## Description

For characters ($\ell=0$, $q$ linear) this is the granularity theorem of Gopalan-O'Donnell-Servedio-Shpilka-Wimmer (Fourier coefficients of an $r$-sparse $\pm1$-valued function lie in $2^{1-\lfloor\log_2r\rfloor}\mathbb Z$, quoted; applied to $1-2f$, of sparsity $\le r+1$, it gives coefficients of the $0/1$ vector $f$ in $2^{-\lfloor\log_2(r+1)\rfloor}\mathbb Z$, so the unique character decomposition has $D\le2\log_2(r+1)$: a yes with $C=2$ in the character case), whose proof by hyperplane restrictions merging characters does not transfer to quadratic phases. A yes, with [[S1481]] ($\deg_{\mathbb F_2}f\le D$ for full-support decompositions), gives the exact-degree law $\chi_{\rm fs}(f)\ge2^{\deg_{\mathbb F_2}(f)/C}-1$ for the full-support rank, hence $\chi_{\rm fs}(t_{3,0})\ge2^{(n-1)/C}-1$ by [[S1482]], with no approximation theorem. It says nothing directly about $\chi$, since flats are cheap for $\chi$ and expensive for $\chi_{\rm fs}$; it is the full-support case of the depth questions around [[S0925]]. Examples meeting it: mod-4 sieves ($r=4$, $D=4$), products of quadric level sets.

## Evidence

`attacks/round29-depth/44-approx-degree.md` Section 1.1(d), Corollary 3.3.

## History

- 2026-10-10 created in round 29 by route 44.
- 2026-10-10 checked by round 29 route 45 (`attacks/round29-depth/45-referee-44.md` section Questions): well posed; the consequence $\chi_{\rm fs}(f)\ge2^{\deg f/C}-1$ (from S1481 with $\kappa=0$) and $\chi_{\rm fs}(t_{3,0})\ge2^{(n-1)/C}-1$ (S1482) re-derived; mod-4 sieve example checked ($\frac14\sum_ji^{j|x|}=t_{4,0}$, $D=4$, degree $3$, `scripts/r29_45_val.py C`). Description: the quoted granularity theorem stated for $\pm1$ functions and translated to $0/1$ vectors. Question, status stays `stated`.
- 2026-10-30 Round 36: takes only the definition of depth, in the preamble of S4200. See attacks/round36-referee/Y4-report.md.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
