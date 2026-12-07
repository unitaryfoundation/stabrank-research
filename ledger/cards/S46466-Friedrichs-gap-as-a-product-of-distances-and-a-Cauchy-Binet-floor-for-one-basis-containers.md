---
id: S46466
aliases: [S46466]
kind: theorem
title: Friedrichs gap as a product of distances; for a one-basis container H^sigma_r the gap to a stabilizer span is at least 2^(-sum of sigma-support dimensions), so mixed LOWCAP holds when V_1 lies in H^sigma_r and the extra terms have small total support
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44260-mixed-lists
uses: [S46460, S46461, S2305, S4550]
related: [S46463, S46465, S44260]
proofs: [attacks/auto-S44260-mixed-lists/README.md#01-agent-mixed]
referees: [attacks/auto-S44260-mixed-lists/referees.md#06-referee-s46466]
superseded_by:
tags: [capture, conditioning, approximate-rank]
lean:
statement_sha: 58635e0517140f44
---

## Statement

Let $\mu$ be as in [[S46461]], and let $H^\sigma_r$, $t_n$ and $\mathrm{cap}$ be as in [[S46460]], with $\mathcal S(k)$ as in [[S46464]].
1. Let $A$ be a subspace and let $V_2$ be spanned by a set $\mathcal L$ of unit vectors. Let $s_1,\dots,s_m\in\mathcal L$ have images forming a basis of $V_2/(V_2\cap A)$. Then $\mu(A,V_2)\ge\prod_{j=1}^m\mathrm{dist}^2\big(s_j,A+\mathrm{span}(s_1,\dots,s_{j-1})\big)$.
2. If $A=H^\sigma_r$ with $r<n/2$ and the $s_j$ are stabilizer states, then $\mu(H^\sigma_r,V_2)\ge2^{-\sum_j\ell_\sigma(s_j)}$, where $\ell_\sigma(s)$ is the dimension of the support of $s$ in the $\sigma$-basis.
3. Let $n\ge300$, $r\le n/30$, $V_1\subseteq H^\sigma_r$, and let $V_2$ be spanned by $k$ stabilizer states with $\sum_j\ell_\sigma(s_j)\le\delta n$. Then $\mathrm{cap}_{V_1+V_2}\le2^{\delta n+1}\big(2\cdot2^{-0.1023n}+\mathcal S(k)F^n\big)$. This is $2^{-\Omega(n)}$ when $\delta<0.1023$ and $\log_2\mathcal S(k)<(\beta-\delta-\eta)n$ for some $\eta>0$, for example $k=o(n^2/\log n)$.

## Description

Support toward [[S46463]].

**Proof** (`README.md#01-agent-mixed`, Proposition 6.1 and Corollary 6.2).
- *Part 1.* $\mu$ is at least the least eigenvalue of the pencil $(M,G)$, with $M_{ij}=\langle s_i|P_{A^\perp}|s_j\rangle$ and $G$ the Gram matrix. That eigenvalue is at least $\det M/\det G\ge\det M$ (Hadamard), and Gram–Schmidt turns $\det M$ into the product.
- *Part 2.* $P_{A^\perp}$ is diagonal in the $\sigma$-basis, so Cauchy–Binet writes $\det M$ as $\sum_X|\det S_X|^2$. Each $\det S_X$ lies in $e^{i\theta}2^{-\sum\ell_j/2}\mathbb Z[i]$, and one of them is nonzero.
- *Part 3.* Apply [[S46461]].

**Limits.** In part 3, $V_1$ must lie in one basis's container, and [[S43700]] does not let one choose the basis. The three-basis container $U_r$ has no diagonal complement, so Cauchy–Binet does not apply to it.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S44260, run 91, PR 192).
- 2026-12-07 refereed by a fresh-context referee (`06-referee-S46466.md`): Correct. Two wording fixes:
  - T1: the phase convention is harmless.
  - T2: the length condition on $k$ is required. It is in part 3 of the Statement.

  Status refereed.
