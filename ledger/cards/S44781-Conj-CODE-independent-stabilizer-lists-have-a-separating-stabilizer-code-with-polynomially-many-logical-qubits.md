---
id: S44781
aliases: [S44781]
kind: conjecture
title: Conj CODE - every linearly independent list of k unit stabilizer states has a separating stabilizer code with at most A k^C logical qubits
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-singly-exponential-floor
uses: [S0001]
related: [S44780, S44782, S44783, S44621]
proofs: []
referees: []
superseded_by:
tags: [conditioning, conjecture, open]
lean:
statement_sha: 33e11c3dd20c6d56
---

## Statement

For an isotropic subspace $Q\subseteq\mathbb F_2^{2n}$ of dimension $n-s$, take Hermitian Paulis $P_1,\dots,P_{n-s}$ over a basis of $Q$ and put $\Pi_\sigma=\prod_j\frac{1+\sigma_jP_j}2$ for $\sigma\in\{\pm1\}^{n-s}$. Call $Q$ *separating* for a list $\phi_1,\dots,\phi_k$ if, for every $\sigma$, the nonzero vectors among $\Pi_\sigma\phi_1,\dots,\Pi_\sigma\phi_k$ are linearly independent.

There are constants $A\ge1$ and $C\ge0$ such that every linearly independent list of $k$ unit stabilizer states, on any number $n$ of qubits, has a separating $Q$ with $s\le Ak^C$.

## Description

- $Q=0$ is always separating, with $s=n$. The content is that $s$ can be bounded independently of $n$.
- Subspaces of separating subspaces are separating (`03-code-projection.md`).
- A strong form, $s\le k-1$, holds in all the random tests below.
- **Examples.**
  - $(|0^n\rangle,|{+}^n\rangle)$ has the separating $Q=\langle Z_iZ_{i+1}\rangle$ with $s=1$.
  - For star words $|0^n\rangle,|0\cdots{+}_i\cdots0\rangle$, no $Z$-type $Q$ with $s<n$ is separating, so $Q$ must in general be chosen outside the frame of any one state.

Through [[S44782]] it gives the singly exponential floor [[S44780]] ([[S44783]]).

## Evidence

`code_test.py` in the round directory: random independent lists on $4$ qubits, $30$ lists for each $k$. The least $s$ found is at most $1,2,2$ for $k=2,3,4$. These are small cases where $s\le n$ anyway, so this is weak evidence.

## History

- 2026-12-03 stated by agent B (claim S43822, PR 149).
