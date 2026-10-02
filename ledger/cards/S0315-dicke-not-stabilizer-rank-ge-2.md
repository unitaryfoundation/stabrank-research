---
id: S0315
aliases: [S0315]
kind: theorem
title: D^n_k is not a stabilizer state for n >= 3, 0 < k < n; chi(D^n_k) >= 2
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004]
related: []
proofs: [writeup/series/03_linear_lower_bound.tex]
referees: [attacks/dicke-program/pipelines/lean/Dicke/DickeGeneral.lean, attacks/dicke-program/pipelines/lean/status.json]
superseded_by:
tags: [Dicke, lower-bound, machine-checked]
statement_sha: 576362fb64f2dfb5
---

## Statement

For $n\ge3$ and $0<k<n$, $D^n_k$ is not a scalar multiple of a stabilizer state, so $\chi(D^n_k)\ge2$.

## Description

Note 3, Theorem 1: the support $\Lambda_k$ is not an affine subspace (three strings of weight $k$ whose sum has weight $\ne k$). Machine-checked in Lean for all $n\ge3$, $1\le k<n$ (`Dicke.DickeGeneral.dickeVec_stabRankP_gt_one`), with the fourteen cell theorems of `Dicke.DickeShared` as special cases.


Machine-checked: the `referees` pointer is a Lean 4 module of the private library (Lean 4.29.1, Mathlib v4.29.1); every final theorem passes `#print axioms` in `Dicke/Audit.lean` with only propext, Classical.choice, and Quot.sound (`attacks/dicke-program/pipelines/lean/status.json`). The referee is the kernel, not a person.

## Evidence

`writeup/series/03_linear_lower_bound.tex` (Theorem 1); Lean `attacks/dicke-program/pipelines/lean/Dicke/DickeGeneral.lean`; module table in `attacks/dicke-program/pipelines/lean/status.json`.

## History

- 2026-10-02 card created from Note 3 of the Dicke series; status `refereed` on the strength of the Lean kernel check.
