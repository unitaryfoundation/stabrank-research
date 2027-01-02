---
id: S48036
aliases: [S48036]
kind: lemma
title: "A choice of sites accounting for all repetitions of active masks"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48030]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/FIVE.md, attacks/auto-S41673-three-state-capture/verify_five.py, attacks/auto-S41673-three-state-capture/five.cpp]
referees: []
superseded_by:
tags: [T-state, capture, stabilizer-codes]
statement_sha: 18d70dee9ff3243f
---

## Statement

For the quotient of [[S48030]] with $\lambda=m/k\ge2$ and mask kernel $K$, there is a set $D$ of $m-2\dim K$ sites such that $|D\cap S|\le |S|-2\dim K_S$ for every support $S$, where $K_S$ is the shortened kernel. For a prescribed list of independent active masks with prefix unions $U_i$, one can require $|D\cap U_i|\ge\lambda i+(\lambda-2)\mathbf 1_{U_i\not\subseteq D}$.

## Description

Take the minimum over supersets to get a monotone submodular function. Retain sites on which its value increases in prefix order. Apply the support bound to the minimizing supersets.

## Evidence

FIVE.md, Section 1. The choice works for any mask dimension.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
