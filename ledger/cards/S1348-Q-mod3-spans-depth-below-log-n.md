---
id: S1348
aliases: [S1348]
kind: question
title: do polynomial-dimension stabilizer spans containing the MOD_3 indicator have depth below (1 - delta) log2 n
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S1340]
related: [S1346, S1342, S1341, S0307, S0620, S0631, S0392, S0426]
proofs: []
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [question, 2-adic, exchange, targets, MOD3, round29]
lean:
statement_sha: 316194064b880e39
---

## Statement

Is there $\delta>0$ such that for every $C$ and all large $n$, every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ with $t_{3,0}\in V$ and $\dim V\le n^C$ has $e^{\min}(V,t_{3,0})\le(1-\delta)\log_2n$?

## Description

The MOD$_3$ analogue of [[S0631]], with a logarithmic instead of a polynomial depth allowance. A basis of $V$ attaining $e^{\min}$ is a decomposition with $\dim V$ terms of depth $\le e^{\min}$ (primitive normalisation of the basis, as in [[S0620]]); by [[S1346]] a decomposition of depth $\le(1-\delta)\log_2n$ has $\ge2^{c\,n^{\delta/2}}$ terms. So a positive answer gives $\chi(t_{3,0})>n^C$ for every $C$, and then $\chi(T^{\otimes m})$ is superpolynomial, far beyond the goal: rigorously by [[S1341]] ($\chi((R|+\rangle)^{\otimes n})\ge(\chi(t_{3,0})-1)/2$) and [[S0307]] ($\chi((R|+\rangle)^{\otimes n})\le(n+1)\chi(T^{\otimes4n})$), without the Sketch [[S1342]]. For the goal alone it would suffice to answer the question for $\dim V\le n^{2+\epsilon}$ with $e^{\min}<\log_2n-2\log_2\log_2n-C_\epsilon$ (consequence (ii) of S1346), but that conclusion, $\chi(t_{3,0})>n^{2+\epsilon}$, reaches $\chi(T^{\otimes m})\ge m^{2+\epsilon'}$ only through a transfer without polynomial loss, i.e. through S1342 (Sketch); the S1341 + S0307 route loses a factor $2(n+1)$. Obstruction: no universal law can do this, since $A(M)\ge\log_2M$ ([[S0392]]; sieve towers reach $2\log_2M$), so at $M=n^C$, $C\ge1$, the hypothesis needs depth below the universal floor; the answer must use $t_{3,0}$ (its $S_n$ symmetry, its high approximate degree, or its relation to $R_{2\pi/3}$, [[S1341]]). Compare the layer route, which tolerates depth $n^{1-2/k-\delta}$ ([[S0620]]).

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` section 3 (c'), Obstruction paragraph.

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 checked by round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1348): well posed; the implication "yes gives superpolynomial $\chi(T^{\otimes m})$" holds via S1346(iii), S1341 and S0307, independent of the Sketch S1342; the "goal alone" variant needs S1342 (Description amended). Question, status stays `stated`.
- 2026-10-30 Edge S0103 dropped: the question and its route use only the depth of S0100; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
