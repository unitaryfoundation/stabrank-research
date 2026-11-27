---
id: S41810
aliases: [S41810]
kind: question
title: Improve the explicit lower bound on the exact T-rank exponent to 0.014
status: stated
priority: goal
date: 2026-11-27
round: attacks/round65-exponent
uses: [S0001, S0300]
related: [S0006, S41570, S41807, S41808, S41809]
proofs: []
referees: []
tags: [T-state, lower-bound, exponent, goal, round65]
statement_sha: 4698a0a8d763e04f
---

## Statement

Can one prove $c_T\ge 7/500=0.014$ for the exact complex stabilizer rank of tensor powers of $|T\rangle$? Equivalently, can one prove $\chi(|T\rangle^{\otimes n})\ge 2^{7n/500}$ for every integer $n\ge1$?

## Description

The research objective is to raise the explicit lower bound on $c_T$. The first benchmark is $0.014$. Record intermediate improvements in Evidence, and open a successor goal if the benchmark is met. The partial-swap construction in [[S41809]] gives $0.013387405734\ldots$ with strict slack. Its reusable estimate [[S41807]] exposes the tradeoff among the weighted code enumerator, the geometry and the cost in $T$ states. A proof by any method answers this question.

## Evidence

[[S41570]] establishes positivity. [[S41809]] gives the current project certificate. [[S0006]] supplies an upper bound.

## History

- 2026-11-27 Opened the quantitative follow-up to the exact-rank goal.
