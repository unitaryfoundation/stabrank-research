---
id: S43147
aliases: [S43147]
kind: theorem
title: Configuration bound - log chi(psi^m) >= m (log phi(W) - b(1 - d(B,C)) - d(B,C) log|G|) for any degeneration W of the Pauli-configuration tensor Lambda_G psi and any spectral point
status: proved
priority: high
date: 2026-12-02
round: attacks/auto-S43146-configuration-tensors
uses: [S0001, S41561]
related: [S43102, S43146, S43148, S43104]
proofs: [attacks/auto-S43146-configuration-tensors/04-reduction.md]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor]
lean:
statement_sha: e03946b6db31bdb1
---

## Statement

Let $b\ge1$, let $G$ be a nonempty set of pairwise non-proportional $b$-qubit Pauli operators $P_g$, and for $\psi\in(\mathbb C^2)^{\otimes b}$ let $\Lambda_G\psi=\sum_{g\in G}(P_g\psi)_A\otimes|g\rangle_B\otimes|g\rangle_C$, a tensor on the parties $A,B,C$ ([[S41561]]) with $V_A=(\mathbb C^2)^{\otimes b}$, $V_B=V_C=\mathbb C^G$. Let $\psi\ne0$ and let $W$ be a degeneration of $\Lambda_G\psi$: for some $e\ge0$ and tensors $W_1,\dots,W_e$, $W+\sum_{j=1}^e\epsilon^jW_j$ is a restriction of $\Lambda_G\psi$ for every $\epsilon\ne0$. Then for every spectral point $\phi$ on $\{A,B,C\}$ and every $m\ge1$,
$$\log_2\chi(\psi^{\otimes m})\ \ge\ m\Big(\log_2\phi(W)-b\big(1-d_\phi(B,C)\big)-d_\phi(B,C)\log_2|G|\Big).$$

## Description

**What it generalises.** [[S43102]] is the case $b=1$, $G=\{I,X,Z\}$, with $W$ the semidirect sum of its Lemma 2. Here the Pauli set, the block size and the degeneration target are free; [[S43146]] and [[S43148]] use it with a matrix multiplication target.

**Proof** (`attacks/auto-S43146-configuration-tensors/04-reduction.md`, Section 1).
- **Stabilizer side.** For an $n$-qubit stabilizer state $s$, the vectors $P_gs$, $g\in G^m$, are pairwise parallel or orthogonal. So $\Lambda_{G^m}s$ is a direct sum of at most $2^n$ tensors $e_x\otimes E^{(m_x)}_{BC}$, with $\sum m_x=|G|^m$, and $\phi(\Lambda_{G^m}s)\le2^{n(1-t_A)}|G|^{mt_A}$ by concavity.
- **Power side.** By multiplicativity and monotonicity under degeneration (a Vandermonde argument), $\phi(\Lambda_{G^m}\psi^{\otimes m})=\phi(\Lambda_G\psi)^m\ge\phi(W)^m$.
- **Combining.** Linearity and subadditivity over a stabilizer decomposition give the bound.

**Limits.** A degeneration $W$ of $\Lambda_G\psi$ has border rank at most $|G|$, so $\phi(W)\le|G|$. Under the claimed exact rectangular exponents, this rank counting alone does not cap the rate below $0.07$ (note 03 of the round). In the small cases computed it does make larger blocks lose to $\mathcal L_1$ (note 02). Nothing follows for approximate rank: the stabilizer side uses exact stabilizer states.

## Evidence

`attacks/auto-S43146-configuration-tensors/04-reduction.md`, Sections 0 and 1. Facts F1 to F4 are those of `attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Section 0; F4' extends F4 to degenerations of any degree.

## History

- 2026-12-02 proved by agent B (round `attacks/auto-S43146-configuration-tensors`); awaiting a referee.
