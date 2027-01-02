---
id: S47940
aliases: [S47940]
kind: lemma
title: "A right cover can reveal more zero positions on the left"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47936, S47938, S47939]
assumes: []
concludes: []
related: [S47933, S47941]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based]
statement_sha: f73fe058a3c13e1e
---

## Statement

For the two-width bipartite cover of [[S47939]], let $T_0$ count the marked zeros, $J$ the first designation, and $K$ the number of undesignated marks in selected zero right blocks. On $K\ge J'=\lfloor y(T_0-J)\rfloor$, the left preimages of $J'$ such marks form a uniform subset of the remaining left zero marks conditional on the first images and fixed words, provided the right assignment ignores the residual matching. This gives the two-case sufficient test of Section 18.2.

## Description

NORM-BASED. For the first moment, replace the uniform return subset by independent choices with probability $y$ at polynomial cost. The second outer selection on the left can depend on these returned positions. All three selections use the same width and each family pays its own group count raised to the same power. If fewer than $J'$ marks are available, use the original inner step on the left and an exponential bound for the indicator of this event.

## Evidence

Sections 18.1 and 18.2 give the choice of right selection counts, order of the sums and successive conditioning. The counting lemma uses no additional planar comparison.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
