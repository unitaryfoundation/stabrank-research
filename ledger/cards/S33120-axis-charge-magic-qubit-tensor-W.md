---
id: S33120
aliases: [S33120]
kind: theorem
title: axis charge - every term of every decomposition of phi tensor W_b (phi non-stabilizer) is charged 2^(-R-dimension); sum <= 6(|T| - ceil(b/2)), products <= 6(|T| - ceil(b/2))
status: refereed
priority: high
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0373, S0317, S0030]
related: [S32892, S32893, S32802, S32800, S32981, S33121]
proofs: [attacks/round52-first-rungs/13-magic-qubit-W.md]
referees: [attacks/round52-first-rungs/20-referee-13.md]
superseded_by:
tags: [W-state, lower-bound, magic-qubit, structure]
lean:
statement_sha: f76b22c2c99446f6
---

## Statement

Let $\phi$ be a qubit state that is not a stabilizer state, $b\ge1$, and $T$ a finite family of stabilizer states on qubits $\{0\}\cup[b]$ with $\phi\otimes W_b\in\operatorname{span}T$; put $e=|T|-\lceil b/2\rceil$. For $s\in T$ let $\tilde A_s\subseteq\mathbb F_2^b$ be the set of $y$ with $s(\cdot,y)\ne0$ (an affine subspace) and $\tilde d_s=\dim\tilde A_s$. Then (1) every $s\in T$ has a unique axis $\sigma_s\in\{X,Y,Z\}$ and an affine $\lambda_s:\mathbb F_2^b\to\mathbb F_2$ such that each column $s(\cdot,y)$, $y\in\tilde A_s$, is a nonzero multiple of the $(-1)^{\lambda_s(y)}$-eigenvector of $\sigma_s$; (2) for each $\sigma$, $\sum_{s\in T,\,\sigma_s=\sigma}2^{-\tilde d_s}\le2e$, so $\sum_{s\in T}2^{-\tilde d_s}\le6e$; (3) at most $6e$ elements of $T$ are product states across $\{0\}\mid[b]$; (4) $\chi(\phi\otimes W_b)\ge\lceil b/2\rceil+1$.

## Description

Line 13 of round 52, Lemma 1, Lemma 2 and Theorem 3. The slice lemma [[S0373]] gives $s=|0\rangle u+|1\rangle\mu Pu$; if the $X$-part of $P$ leaves $\operatorname{supp}u$ the term is classical in the $Z$ basis (two cosets, label = which coset), otherwise $Pu\propto Z^{z}u$ and the term is classical in the $X$ or $Y$ basis with label $z\cdot y+c$. Tests: for each axis $\sigma$ and affine $g$, contract qubit 0 with $\langle\sigma,g(y)|$ column by column; this is a controlled-Pauli Clifford followed by a stabilizer bra, so it maps stabilizer states to stabilizer states or $0$, and it maps $\phi\otimes W_b$ to a weighted $W_b$ with nonzero weights (rank at least $\lceil b/2\rceil$, [[S0317]]), because $\phi$ is not orthogonal to any stabilizer state. A test kills $s$ iff it is on axis $\sigma_s$ and $g=\lambda_s+1$ on $\tilde A_s$, a fraction $2^{-\tilde d_s-1}$ of the tests on that axis; each test kills at most $e$ terms. The six constant tests are the six stabilizer bras and kill exactly the products, one bra each.

Unlike [[S32800]]/[[S32802]] for $W_3\otimes\phi$, no class of terms escapes: one qubit has only three axes. Consequences (same file, Corollary 4): product decompositions have at least $\frac65\lceil b/2\rceil$ terms; if all entangled terms have $\tilde d_s\le d$ the slope is at least $\frac12\cdot\frac K{K-1}$, $K=6(1+2^d)$; $\kappa_\phi(3)\in\{3,4\}$, with $3$ for the Clifford orbit of $|0\rangle+2|1\rangle$. The same holds for targets $\phi_0\otimes|0^b\rangle+\sum_j\phi_j\otimes|f_j\rangle$ with all $\phi_j$ non-stabilizer (Proposition `prop:weighted` of `writeup/wstate/main.tex` for the point mass). Transfer to $\psi_{3,b}$: [[S33121]]. What it cannot do: it is an upper bound on the low-dimensional mass; slope above $\frac12$ needs a lower bound on it ([[S33122]], [[S33127]]).

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Sections 1.2 to 1.4.

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/20-referee-13.md (fixes listed there).
