---
id: S45103
aliases: [S45103]
kind: theorem
title: reduction - BWX (S45100) with constants (A,C) implies polynomial rank-extent S_opt(k) <= A 9^C (k/2)^(C-1), by Babai rounding in the span lattice; hence S42120, and EXT_3 (S43110) when C <= 4
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S39565-barnes-wall-reduction
uses: [S0001, S2301, S45101, S42214]
assumes: [S45100]
concludes: [S42120]
related: [S45102, S43110, S39565]
proofs: [attacks/auto-S39565-barnes-wall-reduction/README.md#03-polynomial]
referees: [attacks/auto-S39565-barnes-wall-reduction/referees.md#05-referee-s45103]
superseded_by:
tags: [reduction, rank-extent, lattice]
lean:
statement_sha: 491f2dda791da900
---

## Statement

Suppose [[S45100]] (BWX) holds with constants $(A,C)$, $A\ge1$, $C\ge1$. Then for every $k\ge1$, every $n$ and every nonzero $v\in(\mathbb C^2)^{\otimes n}$ with $\chi(v)\le k$,
$$\xi(v)\le A\,9^C\,(k/2)^{C-1}\,\|v\|^2,$$
with $\xi$ the stabilizer extent of [[S2301]]. In particular [[S42120]] holds with degree $C-1$, and if $C\le4$ then [[S43110]] holds.

## Description

**Proof** (`03-polynomial.md`). NORM-BASED.
- **Span lattice.** The phase-corrected states $\omega_js_j$ and $i\omega_js_j$ ([[S45101]] part 3) are a $\mathbb Z$-basis of norm-1 vectors of a lattice $M\subseteq L_n$, of rank $2k$, in the span $W$.
- **Covering radius.** Babai's nearest-plane rounding gives covering radius at most $\frac12\sqrt{2k}$, since Gram–Schmidt vectors are no longer than the basis vectors.
- **Iterated rounding.** Rounding $2\sqrt{k/2}\,x_t$ repeatedly writes a unit $v$ as $\sum_t2^{-t}b_t/R$ with $b_t\in M$ and $\|b_t\|\le3\sqrt{k/2}$.
- **Conclusion.** BWX on each $b_t$ and the triangle inequality for $\xi^{1/2}$ give the bound.

**Literature.** Rounding a vector of a stabilizer span to a nearby Barnes–Wall lattice point is in Kalra–Sinha (arXiv:2503.04101). A summary of its Lemma 40 and Corollary 41, not checked verbatim, says it uses randomized rounding to distance $\sqrt{2k}$ over $\mathbb Z[i]$. They use it to bound the approximate Barnes–Wall norm by the rank (their Theorem 7). What is new here is the step to extent through BWX, and the iterated rounding that makes it exact.

**Compared with [[S45102]].** No lattice reduction is needed, and neither is the minimum of $L_n$. The conclusion is polynomial instead of quasi-polynomial, so it reaches [[S42120]] rather than only [[S39565]].

**Consequence for BWX.** [[S42214]] gives a 3-qubit vector of rank 2 with extent $12/5$. Through tensor powers this gives $\mathcal S_{\rm opt}(2^m)\ge(12/5)^m$, so BWX can hold only with $C\ge1+\log_2(12/5)\approx2.263$.

**Reaching S43105.** BWX with $C\le4$ gives EXT_3, and through the chain of [[S43110]] it gives the goal $c_T\ge0.07$.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S39565, PR 158, run 49).
- 2026-12-03 refereed: Correct (`05-referee-S45103.md`, fresh-context referee). The referee checked BWX in the form given in the proof file, because it could not open S45100. The prover confirmed that the S45100 `## Statement` is the same: constants $A,C\ge1$ with $\xi(b)\le A\|b\|^{2C}$ for all $n$ and all nonzero $b\in L_n$.
