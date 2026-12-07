---
id: S46543
aliases: [S46543]
kind: theorem
title: phase-safe code gluing with thickened leaves - the S45860 recursion with the heavy split replaced by thickening around one class gives phase frames with Gram window [1/2,3/2], so d-decomposable lists of k phases have tau <= 2k 2^d; the Z_4 chain is not d-decomposable for d < ceil((s-1)/2)
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S4580-multiscale-frames
uses: [S46540, S45860, S45420, S44940, S44620, S4547]
related: [S4580, S46542, S46544]
proofs: [attacks/auto-S4580-multiscale-frames/README.md#01-agent-multiscale]
referees: [attacks/auto-S4580-multiscale-frames/referees.md#05-referee-s46543]
superseded_by:
tags: [conditioning, full-support, NORM-BASED]
lean:
statement_sha: 1e772bd5f9ade190
---

## Statement

**Setup.** Fix $k\ge1$, $T=10\log_2(2k)+12$ and an integer $d\ge0$, and take the merge at threshold $T$ of [[S45860]] (proof, "Merging at threshold $T$"). For a list $Y$ of at most $k$ phases on $m$ bits, with $\mathcal L(Y)$ its set of Lagrangians and $\mathcal B(\Lambda)$ the phase basis of a phase Lagrangian $\Lambda$, define $\mathrm{PF}_d(Y)$ by the first case that applies:
- (L1) if $|\mathcal L(Y)|\le1$, return $Y$;
- (TH) if some class $C$ on $m$ bits has $\mathrm{rank}(E_y+C)\le d$ for all $y\in Y$, return $\bigcup_y\{u\in\mathcal B(L_C):\langle u,y\rangle\ne0\}$;
- (F) if $K=\bigcap\mathcal L(Y)\ne0$, split $Y$ by $K$-sector and run $\mathrm{PF}_d$ on each part on $m-\dim K$ bits through the encoding of [[S46540]](1), then return the union;
- (G) if $K=0$ and the merge ends with $q\ge2$ classes $Q_j$, run $\mathrm{PF}_d$ on the states of each $K_{Q_j}$-sector of each class through [[S46540]](1), then return the union;
- otherwise fail.

$Y$ is *$d$-decomposable* if $\mathrm{PF}_d(Y)$ does not fail.

1. If $Y$ is $d$-decomposable, then $\mathrm{PF}_d(Y)$ is a list of at most $|Y|2^d$ phases whose span contains $Y$, with Gram eigenvalues in $[\frac12,\frac32]$. Hence $\tau(\mathrm{span}\,Y)\le2k2^d$, with $\tau$ as in [[S4547]].
2. The chain $\phi_j=\prod_{l\le j}i^{x_l}$, $j<s$, of [[S46542]] is not $d$-decomposable for $d<\lceil(s-1)/2\rceil$.

## Description

This is the phase-safe part of the recursion of [[S45860]]. The heavy split, the one step that leaves the phases ([[S46540]](2)), is replaced by thickening. Code gluing measures how far apart things are by pairing ranks of common intersections, not by centre distances, so it escapes [[S46542]]. It does not cover cohesive chains (part 2).

Two facts left implicit in the proof file were proved by the referee:
- decomposability does not depend on the merge order;
- it does not depend on the choice of encodings.

**Proof** (`README.md#01-agent-multiscale`, Theorem C and Proposition C1; NORM-BASED).
- *Phases:* by induction through [[S46540]](1).
- *Size:* by expansion counts at the leaves.
- *Window:* Lemma 4 of [[S45860]], with at most $\lfloor kT\rfloor$ gluing nodes per path, each widening by at most $\frac32k^{3/2}2^{-T/2}$.
- *Part 2:* adjacent classes have pairing rank 1, which is below $T$, by [[S46540]](3). So the merge ends with one class, and (TH) needs $2d\ge s-1$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S4580, run 93, PR 194).
- 2026-12-07 refereed by a fresh-context referee (`05-referee-S46543.md`): Correct. Fixes, in the Statement and `uses`:
  - define $\mathrm{PF}_d$ in full, including its dependence on $k$ through $T$ and the absence of the steps (L2) and (S);
  - add [[S44620]].

  Not a duplicate: [[S45860]], [[S45300]] and [[S45420]] give stabilizer frames, not phase bases. Status refereed.
