---
id: S47950
aliases: [S47950]
kind: lemma
title: "Two conditional means suffice to count the return positions"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47938, S47949]
assumes: []
concludes: []
related: [S47940, S47945]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/TILTS.md, attacks/auto-S47922-two-sided/AVERAGE.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_average.py, attacks/auto-S47922-two-sided/average.json]
referees: []
superseded_by:
tags: [approximate-rank, partial-swap, norm-based]
statement_sha: db5b6c5b049681d1
---

## Statement

Use the uniform matching of [[S47938]] and the conditional distributions of AVERAGE.md, Section 2. Retain matchings with at most $\lceil\log m\rceil$ vertices whose radius-two neighborhood is not a tree. They have probability $1-o(1)$. For fixed compatible words, reveal which right marks meet zero left blocks and let $k$ count them on each right block. For an edge to a zero right block the two conditional return probabilities are
$$
 b_k^0=\mathbb E_{\mathrm{Bin}(k-1,\theta)}\beta_{ks},\qquad
 b_k^1=\mathbb E_{\mathrm{Bin}(k,\theta)}\beta_{ks},
$$
with $b_0^0=0$. With the monotonicities in (3), the expected left charge multiplied by the indicator of retention is bounded up to a polynomial by the product of binomial averages in (5) with means per trial (4). The expectation is over the remaining uniform permutations, before conditioning on retention.

## Description

The two classes are zero and nonzero left blocks. Each class is assigned its own random permutation of probabilities.

## Evidence

AVERAGE.md, Sections 2–3. Bound the exceptional vertices first. For each class use monotonicity on ordered subsets, then bound the cost of sampling with replacement separately in each block.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
