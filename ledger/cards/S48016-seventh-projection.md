---
id: S48016
aliases: [S48016]
kind: lemma
title: "A seventh projection raises the six-outcome capture parameter to 0.684229523927"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S48011]
assumes: []
concludes: []
related: [S41673, S48012]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: a0131ffc0a1189ef
---

## Statement

Let $F=\cos^2(\pi/8)$ and $p$ be the unique positive root of $(4F^2/3)^p+2^{-p}+F^p=5/2$. Under the branch hypotheses of [[S48011]], suppose in addition that contracting a first qubit against $T$ never increases total cost throughout the recursion. Then $\|P_V T^{\otimes n}\|^2\le F^n K^{1/p}$, with $0.6842295239271<p<0.6842295239272$. Intermediate lists may use any unit vectors for which these branch assumptions hold.

## Description

NORM-BASED. In the H coordinates, a counterexample would force the two probabilities of the nearest letters to sum to at least $3/2$. Use Hölder on these two outcomes and on the two opposite outcomes separately near the midpoint. The argument of [[S48011]] works away from the midpoint with the larger parameter.

## Evidence

Section 9.1 and the function seventh in verify.py.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
