---
id: S0001
aliases: [S0001]
kind: definition
title: stabilizer rank chi and the T state
status: stated
date: 2026-09-05
round: attacks/00-brief.md
uses: []
tags: [definition, T-state]
statement_sha: eaf9f6b8fe355149
---

## Statement

For $\psi\in(\mathbb C^2)^{\otimes n}$, the stabilizer rank $\chi(\psi)$ is the least $r$ such that $\psi=\sum_{i=1}^r c_i\,\phi_i$ with each $\phi_i$ an $n$-qubit stabilizer state and $c_i\in\mathbb C$. The magic state is $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, and $T^{\otimes n}$ abbreviates $|T\rangle^{\otimes n}$.

## Description

The central quantity of the project. Everything about $T^{\otimes n}$, cat states, $W_n$ and Dicke states is measured in $\chi$. Stabilizer states are the orbit of $|0^n\rangle$ under the Clifford group; equivalently the states with amplitudes of the form (constant) $\cdot\, i^{q(x)}(-1)^{\ell(x)}$ on an affine subspace, $q$ a $\mathbb Z_4$-quadratic form.

## Evidence

Problem brief: `attacks/00-brief.md`.

## History

- 2026-10-02 card created (seed).
