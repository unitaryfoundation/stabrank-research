---
id: S41819
aliases: [S41819]
kind: theorem
title: Subadditive capture SA_T holds for all 2-dimensional stabilizer spans (all n) and all spans at n <= 6
status: refereed
date: 2026-11-28
round: attacks/round66-exponent-push
uses: [S0001, S0040, S41670]
related: [S41673, S41671, S41812]
proofs: [attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md, attacks/round66-exponent-push/verify_line19_certificates.py]
referees: [attacks/round66-exponent-push/26-referee-line19-records-and-line17-core-collapse.md, attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md]
tags: [T-state, capture, approximate-rank, sparsification, round66]
statement_sha: d248421519f83c2c
---

## Statement

Let $F = \cos^2(\pi/8) = (2+\sqrt{2})/4$. For every $n\ge 2$, the largest and second-largest stabilizer fidelities of $|T\rangle^{\otimes n}$ are exactly
$$
F_1(n) = F^n, \qquad F_2(n) = \frac{1}{2} F^{n-2}.
$$
Consequently, Question $\mathrm{SA}_T$ ([[S41673]]) holds unconditionally in the following regimes:
1. For **every** $n\ge 1$ and **every** 2-dimensional subspace $W = \mathrm{span}(|\sigma_1\rangle, |\sigma_2\rangle)$ spanned by two stabilizer states, $\mathrm{cap}_W(|T\rangle^{\otimes n}) \le 2 F^n$.
2. For **every** $n \le 6$ and **every** subspace $W$ spanned by stabilizer states of any dimension, $\mathrm{cap}_W(|T\rangle^{\otimes n}) \le F^n \dim W$.

## Description

Settles the first open cases of [[S41673]] (starting at $(n, \dim W) = (5, 2)$, and all dimensions for $n=5, 6$). The proof first determines the exact top-2 stabilizer fidelities $F_1(n) = F^n$ and $F_2(n) = \frac{1}{2} F^{n-2}$ across all $n$-qubit stabilizer states (Theorem 1.1). For any 2-dimensional stabilizer span $W$, bounding $\mathrm{cap}_W$ via the Gram eigenvalue bound and the gap $F_1(n) - F_2(n)$ settles $\dim W = 2$ for every $n \ge 1$ (Theorem 1.2). Because $3 F^6 > 1$, every span of dimension $\ge 3$ on $n \le 6$ qubits satisfies $F^n \dim W > 1 \ge \mathrm{cap}_W$ trivially, closing all of $n \le 6$ completely (Corollary 1.3).

## Evidence

Proved in `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md` (Theorems 1.1–1.2 and Corollary 1.3) and verified in `attacks/round66-exponent-push/verify_line19_certificates.py`. Independently double-refereed PASS (including exhaustive $n=2,3$ verification) in `attacks/round66-exponent-push/26-referee-line19-records-and-line17-core-collapse.md` and `attacks/round66-exponent-push/32-referee2-line19-records-and-line21-23-binary-dicke.md`.

## History

- 2026-11-28 Adopted double-refereed settlement of [[S41673]] for all 2D stabilizer spans ($\forall n$) and all spans at $n\le 6$.
