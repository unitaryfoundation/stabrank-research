---
id: S42232
aliases: [S42232]
kind: question
title: Q PDR - is the Pauli-distribution rank of T powers superquadratic, chi^Xi_(n^(-C))(T^n) >= n^(2+eps)
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42231-pauli-distribution-rank
uses: [S42231]
assumes: []
concludes: []
related: [S41800, S41581, S41577, S41166, S42221]
proofs: []
referees: []
superseded_by:
tags: [pauli-spectrum, approximate-rank, T-state, question]
lean:
statement_sha: 354f5084c61bce00
---

## Statement

With $\chi^\Xi_t$ as in [[S42231]]: are there constants $C>0$ and $\epsilon>0$ such that $\chi^\Xi_{n^{-C}}(T^{\otimes n})\ge n^{2+\epsilon}$ for all sufficiently large $n$?

## Description

A yes gives the goal [[S41800]] through [[S42233]], by [[S42231]](1), the error reduction [[S41581]] and monotonicity [[S41577]].

PDR is stronger than the goal, since $\chi^\Xi_{\sqrt2\delta}\le\chi_\delta$. It is the exact target of every argument that sees a state only through its Pauli distribution $\Xi_P=\langle P\rangle^2/2^n$ and is continuous in total variation. This covers the stabilizer Rényi entropies and Bell-difference sampling statistics.

**Stability.** Whether PDR is much stronger than the goal is a stability question. Is there $g$ with $g(t)\to0$ such that $\mathrm{TV}(\Xi_f,\Xi_{T^{\otimes n}})\le t$ forces $|\langle f|(\bigotimes_jP_j)T^{\otimes n}\rangle|^2\ge1-g(t)$ for some Pauli string, uniformly in $n$?
- At $t=0$ this holds with $g=0$ ([[S42231]](3)).
- If it holds in general, then $\chi^\Xi_t(T^{\otimes n})\ge\chi_{\sqrt{g(t)}}(T^{\otimes n})$. PDR at constant $t$ is then equivalent to the goal at constant error, and Pauli-distribution arguments lose nothing.
- If it fails, there are states far from every Pauli image of $T^{\otimes n}$ whose Pauli distribution is close to that of $T^{\otimes n}$, and PDR may be false while the goal holds.
- [[S42231]](2) proves the per-qubit form: every one-qubit marginal has purity at least $1-2t$. Summed over qubits it loses a factor $n$.

## History

- 2026-12-02 stated by agent E (run 21, PR 102).
