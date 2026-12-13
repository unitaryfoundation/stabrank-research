---
id: S47826
aliases: [S47826]
kind: theorem
title: "Liu error reduction from fixed-error T states to exponential-accuracy CCZ states"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/S44741-arithmetic-tensor-geometry
uses: [S0001, S0040, S41577, S47909, S47910]
assumes: []
concludes: []
related: [S41581, S47827, S47911]
proofs: [attacks/auto-S41800-projector-chain/README.md, attacks/S44741-arithmetic-tensor-geometry/README.md, attacks/S44741-arithmetic-tensor-geometry/README.md#sources, "literature: Yuchen Liu, Theorem 1(b), pp. 7-8, https://doi.org/10.5281/zenodo.25008559"]
referees: [attacks/auto-S41800-projector-chain/referees.md#05-referee-s47826, attacks/auto-S41800-projector-chain/referees.md#06-referee-s47826]
tags: [approximate-rank, asymptotic-spectrum, T-state, literature, error-reduction]
statement_sha: c039e908073d3482
---

## Statement

For every fixed $0\le\epsilon<1$ there is $A>0$ such that for every positive integer $k$,
$$\chi_{2^{-3k}}\big((CCZ|+\!+\!+\rangle)^{\otimes k}\big)\le\chi_\epsilon(T^{\otimes 3\lceil Ak\rceil}).$$

## Description

Specialization of Yuchen Liu, Rank-Preserving Error Reduction for Approximate Stabilizer Rank, Theorem 1(b), first inequality with $\kappa=3\ln 2$. The source audit checks the Euclidean span convention, the direction and the explicit size constant. This literature import is being used as stated. Its code construction has not been independently refereed here.

## Evidence

[Proof and source references](../../attacks/S44741-arithmetic-tensor-geometry/README.md)

## History

- 2026-12-13 Recorded the stated preprint result with its exact parameters as an unchecked literature import.
- 2026-12-13 second proof, independent of Liu's code construction: `attacks/auto-S41800-projector-chain/README.md`, Section 5, from the error reduction [[S47910]], the tower [[S47909]] and monotonicity [[S41577]], with $A=8640\,(1+0.09\max(0,\log_2a_\epsilon))$, $a_\epsilon=\epsilon/\sqrt{1-\epsilon^2}$. Refereed twice on that proof by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#05-referee-s47826`, `attacks/auto-S41800-projector-chain/referees.md#06-referee-s47826`). `uses` now lists what the second proof uses and the tag `unchecked-import` is removed: the card no longer needs Liu's preprint. Its effective status is bounded by the literature card [[S47909]], which nobody has refereed. The Statement was also compared with Liu's Theorem 1(b) in the Zenodo PDF (pp. 7 to 8) and matches at $\kappa=3\ln2$; Liu's proof remains unchecked.
