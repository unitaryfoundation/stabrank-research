---
id: S48282
aliases: [S48282]
kind: lemma
title: "A single-site restriction on any failure of the product bound at p equal to 0.7128"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S41673-three-state-capture
uses: [S48011]
assumes: []
concludes: []
related: [S41673, S48041]
proofs: [attacks/auto-S41673-three-state-capture/THIRD.md, attacks/auto-S41673-three-state-capture/verify_third.py, attacks/auto-S41673-three-state-capture/ERASURE.md, attacks/auto-S41673-three-state-capture/README.md]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: bfbd39e87c398a12
---

## Statement

Let $F=(2+\sqrt2)/4$, $t=\sqrt2-1$, $h=\sqrt F(1,t)$, $g=\sqrt F(-t,1)$, $p=0.7128$ and $u=\sqrt F(h+t\zeta g)$. Suppose a one-qubit density matrix $\rho$ satisfies $\rho-uu^*\succeq0$. If the sum of $(|\langle b|u\rangle|^2/\langle b|\rho|b\rangle)^p$ over all six normalized Pauli eigenstates $b$ is strictly less than five, with $0/0$ counted as zero, then $|\Re\zeta|<0.59$.

## Description

The two positive Pauli outcomes use the same residual matrix. Taking its trace against a weighted pair of projectors improves the cutoff from the separate estimates.

## Evidence

THIRD.md, Section 5 and the one-site bound in README.md, Section 7.1. The checker verifies the coarse threshold and the support lines over 241 subintervals.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
