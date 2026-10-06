---
id: S0031
aliases: [S0031]
kind: lemma
title: projection-separation lemma (Lemma A)
status: refereed
date: 2026-09-08
round: attacks/round3-W
uses: [S0001]
proofs: [attacks/round3-W/01-restriction-linear.md, writeup/wstate/main.tex]
referees: [attacks/round3-W/REPORT.md]
tags: [W-state, lower-bound, technique]
lean: partial: Dicke.W.ProjSep.projsep (the case L_0 = <Z_1, ..., Z_n>: either |supp psi| <= chi(psi) or some Hermitian Pauli projector Pi with nonzero X-part has chi(Pi psi) + 1 <= chi(psi); a general Lagrangian L_0 is not formalized)
statement_sha: ad09924fb97db9aa
---

## Statement

Let $L_0$ be a Lagrangian (maximal commuting set of Paulis) and $\mathrm{supp}_{L_0}\psi$ the support of $\psi$ in the $L_0$-eigenbasis. Then
$$\chi(\psi)\ \ge\ \min\Big(|\mathrm{supp}_{L_0}\psi|,\ 1+\min_{q\notin L_0,\ \pm}\chi(\Pi_{\pm W_q}\psi)\Big),$$
where $W_q$ ranges over Paulis outside $L_0$ and $\Pi_{\pm W_q}$ are their eigenspace projectors.

## Description

The one lower-bound tool of the project that uses linearity exactly once (a non-pointwise Pauli projector applied termwise). Sharpened on branch `opus5` to $\min_L\max_{q\in L\setminus L_0}$ with the corollary that failure sets with $|B\setminus L_0|<2^{n-1}$ are harmless. Each application costs one term per step, which is why it caps at linear for $D^n_2$ (round 4-D).

## Evidence

`attacks/round3-W/01-restriction-linear.md`; `writeup/wstate/main.tex`.

Lean (2026-10-05): `Dicke.W.ProjSep.projsep` is the dichotomy for the computational-basis Lagrangian, built on `Dicke.W.PauliProj.IsStabP.pauliProj` (a Hermitian Pauli projector sends a stabilizer state to zero or a stabilizer state), `Dicke.W.PauliProj.stabRankP_pauliProj_add_one_le` (one killed term), and `Dicke.W.Lagrangian.IsStabP.exists_killing_proj` (every non-point stabilizer state is killed by a Pauli projector with nonzero X-part); axioms audited in `lean/Dicke/W/Audit.lean` (propext, Classical.choice, Quot.sound only).

## History

- 2026-10-02 card created (seed).
- 2026-10-05 `lean:` field added (partial).
