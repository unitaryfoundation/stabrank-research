---
id: S0314
aliases: [S0314]
kind: theorem
title: slice monotonicity: chi(D^n_k) >= max(chi(D^(n-1)_k), chi(D^(n-1)_(k-1)))
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004]
related: [S0018]
proofs: [writeup/series/03_linear_lower_bound.tex]
referees: [lean/Dicke/DickeShared.lean, lean/status.json]
superseded_by:
tags: [Dicke, lower-bound, machine-checked]
lean: proved: Dicke.DickeShared.stabRankP_dickeVec_ge_max
statement_sha: 879d0d4cc15d195a
---

## Statement

For $1\le k\le n-1$: $\chi(D^n_k)\ge\max\{\chi(D^{n-1}_k),\chi(D^{n-1}_{k-1})\}$. In particular $\chi(D^n_k)$ is nondecreasing in $n$ for fixed $k$.

## Description

Note 3, Corollary 4: restrict the last qubit to $|0\rangle$ or $|1\rangle$ (a Pauli projection), which maps $\delta_{n,k}$ to $\delta_{n-1,k}$ or $\delta_{n-1,k-1}$ and never increases $\chi$. Machine-checked in Lean for all $n,k$ (`Dicke.DickeShared.stabRankP_dickeVec_ge_max`). The workhorse of the exact table [[S0327]] and of the propagation of the $(7,2)$ exclusion [[S0328]] to $(8,2)$, $(8,3)$, $(9,4)$; a sharper restriction inequality for $T^{\otimes n}$ is Farrokh's [[S0018]].


Machine-checked: the `referees` pointer is a Lean 4 module of the private library (Lean 4.29.1, Mathlib v4.29.1); every final theorem passes `#print axioms` in `Dicke/Audit.lean` with only propext, Classical.choice, and Quot.sound (`lean/status.json`). The referee is the kernel, not a person.

## Evidence

`writeup/series/03_linear_lower_bound.tex` (Corollary 4); Lean `lean/Dicke/DickeShared.lean`; module table in `lean/status.json`.

Lean module now at `lean/Dicke/DickeShared.lean` (`stabRankP_dickeVec_ge_max`, for all `n`, `k`); table `lean/status.json`.

## History

- 2026-10-02 card created from Note 3 of the Dicke series; status `refereed` on the strength of the Lean kernel check.
- 2026-10-05 `lean:` field added (proved); Lean pointers moved from `attacks/dicke-program/pipelines/lean/` to `lean/`, the modules' tracked home since 2026-10-05.
- 2026-10-05 hypergraph generalization in Lean: `Dicke.Layer.Restrict.stabRankP_edgeRestrictMany_le` (any edge set, any pattern on the last m coordinates) and its Dicke instance `Dicke.Layer.Restrict.stabRankP_dickeVec_le_of_restrict` (chi(D^n_(k-w)) <= chi(D^(n+m)_k) for a pattern of weight w <= k).
