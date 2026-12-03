---
id: S44782
aliases: [S44782]
kind: theorem
title: frame floor and code floor - independent stabilizer lists have lambda_min >= e^(-1) 2^(-sum_i D(L_0,L_i)) for every Lagrangian L_0, and >= e^(-1) 2^(-k s) when a stabilizer code with s logical qubits separates them
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-singly-exponential-floor
uses: [S0001, S42229]
related: [S44620, S44621, S44780, S44781, S44783]
proofs: [attacks/auto-S43822-singly-exponential-floor/README.md#02-frame-floor, attacks/auto-S43822-singly-exponential-floor/README.md#03-code-projection]
referees: [attacks/auto-S43822-singly-exponential-floor/referees.md#04-referee-s44782]
superseded_by:
tags: [conditioning, stabilizer-geometry]
lean:
statement_sha: f368e1d35488ea80
---

## Statement

Let $\phi_1,\dots,\phi_k$ be linearly independent unit stabilizer states on $n$ qubits, with Lagrangians $L_i\subset\mathbb F_2^{2n}$ (stabilizer groups modulo phases) and Gram matrix $G$. Write $D(L,L')=n-\dim(L\cap L')$, as in [[S42229]].

1. For every Lagrangian subspace $L_0\subset\mathbb F_2^{2n}$: $\det G\ge2^{-\sum_iD(L_0,L_i)}$ and $\lambda_{\min}(G)\ge e^{-1}2^{-\sum_iD(L_0,L_i)}$.
2. Let $Q\subseteq\mathbb F_2^{2n}$ be isotropic of dimension $n-s$, with Hermitian Paulis $P_1,\dots,P_{n-s}$ over a basis of $Q$ and $\Pi_\sigma=\prod_j\frac{1+\sigma_jP_j}2$ for $\sigma\in\{\pm1\}^{n-s}$. If, for every $\sigma$, the nonzero vectors among $\Pi_\sigma\phi_1,\dots,\Pi_\sigma\phi_k$ are linearly independent, then $\lambda_{\min}(G)\ge e^{-1}2^{-ks}$.

## Description

**Proof** (`02-frame-floor.md`, Lemma A; `03-code-projection.md`, Lemma B).
- (1): map $L_0$ to the $Z$-type Lagrangian by a Clifford. In the standard form, column $i$ is $2^{-r_i/2}$ times a vector with entries in $\{0,\pm1,\pm i\}$, and $r_i=D(L_0,L_i)$. Cauchy–Binet and one nonzero $k\times k$ minor in $2^{-\sum r_i/2}\mathbb Z[i]$ give $\det G\ge2^{-\sum r_i}$. AM–GM on the eigenvalues, which sum to $k$, gives $\det G<e\lambda_{\min}$.
- (2): $G=\sum_\sigma G_\sigma$, where $G_\sigma$ is the Gram matrix of the projected list. Each nonzero $\Pi_\sigma\phi_i$ is a multiple of a stabilizer state whose Lagrangian contains $Q$. So (1) with any Lagrangian $L_0\supseteq Q$ gives each normalized projected list $\lambda_{\min}\ge e^{-1}2^{-ks}$. Summing with the weights $\|\Pi_\sigma\phi_i\|^2$, which add up to $1$ over $\sigma$, gives the claim.

**Comparison.**
- (1) with $L_0=L_1$ gives $e^{-1}2^{-(k-1)\Delta}$ at diameter $\Delta$. This improves part 3 of [[S44620]] ($2^{-2m\Delta}m^{-5m/2}$) and needs no Galois theory.
- (2) with $Q=0$ is (1). Its use is that $s$ may be much smaller than $n$: see the code conjecture [[S44781]] and the reduction [[S44783]].

## Evidence

Proof files above.

## History

- 2026-12-03 proved by agent B (claim S43822, PR 149); awaiting a referee.
- 2026-12-03 fresh-context referee `04-referee-S44782.md`: Correct, with no required fixes.
  - Both parts were re-derived, with hand tests: $(|0\rangle,|{+}\rangle)$ attains the determinant bound, and $(|00\rangle,|{++}\rangle)$ with $Q=\langle ZZ\rangle$ is consistent with part 2.
  - Optional fixes applied in the proof files: the $k=1$ case, the stabilizer-membership step, the minimum over nonempty supports, and the sign remark.
  - The Comparison claims were not checked.
  - Status set to refereed.
