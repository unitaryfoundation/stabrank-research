---
id: S48029
aliases: [S48029]
kind: lemma
title: "A minimal failure of postselection capture has only full Pauli sites"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48028]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/CHECKS.md, attacks/auto-S41673-three-state-capture/verify_checks.py]
referees: []
superseded_by:
tags: [T-state, capture, stabilizer-codes]
statement_sha: a742d3200a8490fe
---

## Statement

Consider $F^{-n}|\langle s|h^{\otimes n}\rangle|^2\le\theta(U)S_U(0)$ with $F=\cos^2(\pi/8)$, under the hereditary block hypotheses of CHECKS.md. A smallest counterexample has two independent local Pauli labels at each site. For $U_i$ acting trivially at site $i$, equality of the two positive fractions forces $S_U(0)<R S_{U_i}(0)$, with $R/(1-R)<0.641$.

## Description

For a mixed one-site marginal, express the amplitude using the positive Z and X projections. In a single axis case, weight the Cauchy–Schwarz bound by $1/\sqrt2$ and $1-1/\sqrt2$.

## Evidence

CHECKS.md, Section 2 and the rational test local() in verify_checks.py.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
