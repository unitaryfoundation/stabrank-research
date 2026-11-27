---
id: S2601
aliases: [S2601]
kind: computation
title: Computational verification of diagonal-Clifford simultaneous full-support reduction for n up to 8
status: proved
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2600]
assumes: []
concludes: []
related: [S0685, S1485, S2107]
proofs: [attacks/round31-argon/16-computational-audit-dicke-sl.md#sec-1, scripts/round31_argon_audit.py]
referees: []
superseded_by:
tags: [computation, diagonal-clifford, full-support, nullity-distribution, sinha-lovitz]
statement_sha: d36514bbcdc19776
---

## Statement

Exhaustive enumeration over all $2^{n(n+1)/2}$ binary symmetric matrices $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ for $n \in \{3, 4, 5\}$ and all support codimensions $t_0 \in \{0, 1, \dots, n\}$ verifies that $\mathbb{E}_B[2^{t(H^{\otimes n}D_B|s\rangle)}] = 2 - 2^{t_0 - n}$ with zero numerical error, and that $t(H^{\otimes n}D_B|s\rangle)$ follows the exact nullity distribution of a uniformly random $d \times d$ symmetric matrix over $\mathbb{F}_2$ ($d = n - t_0$). Across $2000$ random trials per pair $(n, k)$ for $3 \le n \le 8$ and $2 \le k \le 10$, a single uniformly random $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ achieves $\sum_{i=1}^k 2^{t_i(H^{\otimes n}D_B)} \le 2k - 1$ with empirical probability between $58.2\%$ and $81.2\%$.

## Description

Computes the exact expectation and full distribution of $2^{t(H^{\otimes n}D_B|s\rangle)}$ by both state-vector Fast Walsh-Hadamard Transform and symplectic kernel rank over $\mathbb{F}_2$, and benchmarks the empirical success rate of simultaneous full-support reduction for $k$-tuples of stabilizer states on $n = 3, \dots, 8$. Because the nullity distribution of a $d \times d$ symmetric matrix over $\mathbb{F}_2$ places $>84\%$ of its mass on $2^t \in \{1, 2\}$ while having mean $2 - 2^{-d} < 2$, the sum $\sum_{i=1}^k 2^{t_i}$ falls below $2k$ with probability exceeding $58\%$ for all $k \in \{2, \dots, 10\}$.

## Evidence

Verified in `scripts/round31_argon_audit.py` (Task 1A–1C) and documented in `attacks/round31-argon/16-computational-audit-dicke-sl.md` (Section 1.2).

## History

- 2026-10-22 created and verified in round 31 by Agent 16 (Route 16).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
