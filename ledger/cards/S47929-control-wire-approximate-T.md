---
id: S47929
aliases: [S47929]
kind: theorem
title: "An unmeasured control gives small-error T lower rates 0.0195129 and 0.0195865"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47900, S47903, S47904, S47912, S47927]
assumes: []
concludes: []
related: [S47914, S47923, S47926, S47928]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [approximate-rank, partial-swap, norm-based, planar-stability, lower-bound, T-state]
statement_sha: 4be8b3087b0a8474
---

## Statement

For complex approximate stabilizer rank of $T^{\otimes m}$ let $c(\kappa)$ denote the liminf of the base-two log rank divided by $m$ at Euclidean error $2^{-\kappa m}$. Using [[S47927]],
$$
 c(0.0163)\ge0.0195129,\qquad c(0.0192)\ge0.0195865 .
$$
Using only the four-site comparison [[S47912]] in place of [[S47927]], $c(0.0163)\ge0.019329$.

## Description

Keep the control of the partial swaps on the first outer leg. Its phase can be removed locally for spectral pricing. This allows arbitrary random binary controls on groups of one or two Bell pairs. They cost three or five T states per group. Two independent trials using the same approximant give a product of errors. Giving the control its own antipodal wire avoids a transport loss. The comparison uses the unchecked ATG input, just as [[S47914]] does. These estimates improve that card at exponentially small error. They are separate from the fixed-error estimate in [[S47926]].

## Evidence

Sections 9.2–9.5. The verifier tests all faults and inputs for both encodings, the control translation, the moment, the transport margins, the relative error condition and the rational comparisons.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
