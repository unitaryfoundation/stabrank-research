---
id: S0003
aliases: [S0003]
kind: definition
title: unit rank nu (Pauli-pair rank)
status: stated
date: 2026-09-18
round: attacks/round13-pairs
uses: [S0001]
tags: [definition, T-state, pairs]
statement_sha: 04f4b2d22916129f
---

## Statement

For an $n$-qubit state $\psi$,
$$\nu(\psi)\;=\;\min\{\chi(B):\ B\in(\mathbb C^2)^{\otimes(n+1)},\ (\langle T|\otimes I)\,B\ \propto\ \psi\}.$$
Equivalently $\nu(\psi)$ is the least number of *units* whose span contains $\psi$, a unit being a stabilizer ray or a pair ray $t+\bar\omega\lambda\,u$ ($t,u$ stabilizer states, $\omega=e^{i\pi/4}$, $|\lambda|=1$).

## Description

Introduced in round 13 to decide the Pauli-pair route of [[S0014]]: a decomposition of $T^{\otimes(b+1)}$ into $r$ Pauli pairs gives $\chi(T^{\otimes(n+b)})\le r\,\chi(T^{\otimes n})$, so the exponent satisfies $\alpha\le\log_2\nu(T^{\otimes(b+1)})/b$. Unit-projection lemma: every signed Pauli in a pair's agreement subgroup sends a $k$-unit vector to a $\le(k-1)$-unit vector.

## Evidence

`attacks/round13-pairs/README.md` (formalism section).

## History

- 2026-10-02 card created (seed).
