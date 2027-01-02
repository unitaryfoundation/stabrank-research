---
id: S48057
aliases: [S48057]
kind: lemma
title: "Completing a partial parity map preserves the expected weight off its domain"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48043]
assumes: []
concludes: []
related: [S48050, S48058]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/LONG.md]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 34f646b39e2ebf00
---

## Statement

Give binary words weights $w_z\ge0$ with $w_0=0$. For a binary matrix $G$ with $d$ rows set $S(G)=\sum_z w_z-2^d\sum_{Gz=0}w_z$. For $A\le\ker G$ and $f:A\to\mathbb F_2^s$ linear, some extension $Y$ to all words satisfies
$$
 S\binom GY-S(G)\ge 2^d\left(\sum_{z\in A}w_z-2^s\sum_{z\in\ker f}w_z\right).
$$

## Description

Choose a uniform extension. The value at any fixed word outside $A$ is uniform, so the average gain is the displayed expression. This allows arbitrary compatible parity prescriptions on a subspace. All weights in the subspace must be counted.

## Evidence

LONG.md Section 1. The one-row identity there also gives a way to search for a matrix whose complete weight profile can then be checked.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
