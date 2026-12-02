---
id: S33460
aliases: [S33460]
kind: proposition
title: pencil rank sigma(b) >= ceil(b/2) + 2 for b >= 3; sigma(3) = sigma(4) = 4; at b = 3 the rigid t = 2 decomposition is strictly cheaper than the generic rank
status: refereed
priority: normal
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0030, S0316, S0373, S33120, S33342, S33341]
related: [S33344, S33130, S32892, S0335, S33340, S33461]
proofs: [attacks/round52-first-rungs/27-referee-17.md]
referees: [attacks/auto-S33460-referee-pencil-rank/referees.md#01-referee-s33460-s33461]
superseded_by:
tags: [W-state, magic-qubit, genericity, lower-bound, exact-values]
lean:
statement_sha: aaee4d24defecbd7
---

## Statement

With $\sigma(b)$ as in [[S33342]] (the least number of stabilizer states on $1+b$ qubits whose span contains $|0\rangle\otimes W_b$ and $|1\rangle\otimes W_b$): $\sigma(b)\ge\lceil b/2\rceil+2$ for every $b\ge3$. Hence $\sigma(3)=\sigma(4)=4$, and $\chi((|0\rangle+t|1\rangle)\otimes W_b)=4$ for $b\in\{3,4\}$ and every $t\notin\mathbb Q(\zeta_8)$, while $\chi((|0\rangle+2|1\rangle)\otimes W_3)=3$.

## Description

Span argument, no charging of terms. Suppose $B+1$ stabilizer states ($B=\lceil b/2\rceil$) span a space containing $\mathbb C^2\otimes W_b$. They are independent and $\varphi\otimes W_b=\sum_jc_j(\varphi)s_j$ with $c_j$ linear and nonzero. At the projective zero $\varphi_1$ of $c_1$, $\varphi_1\otimes W_b$ is a combination of $B$ states, so by [[S33120]] ($\chi(\phi\otimes W_b)\ge B+1$ for non-stabilizer $\phi$) $\varphi_1$ is a stabilizer qubit state and the $B$-term decomposition is optimal. [[S0316]] with the Pauli on qubit $0$ fixing $\varphi_1$ makes those $B$ terms eigenvectors of it, and contracting with $\langle\varphi_1|$ shows they are all $\varphi_1\otimes w$. Contracting $\varphi_1^\perp\otimes W_b$ with $\langle\varphi_1^\perp|$ then leaves $W_b$ a multiple of one stabilizer state, false for $b\ge3$. Upper bound $2B$ row by row; equality with $\chi$ off $\mathbb Q(\zeta_8)$ is [[S33342]](a) (off $\mathbb Q(i)$ by [[S33461]]). The value $3$ at $t=2$ is [[S33341]]. So the rigid decomposition of [[S33341]] is strictly cheaper than every decomposition whose span contains the pencil, which the route file of line 17 asserted with only $\sigma(3)\in\{3,4\}$ in hand. The conjecture $\sigma(b)=2\lceil b/2\rceil$ of [[S33344]] holds for $b\le4$; the first open cells are $\sigma(5),\sigma(6)\in\{5,6\}$. A second proof at $b=3$, via the six decompositions [[S33340]], the lift [[S33341]] and the slice lemma [[S0373]], is in the referee file. The argument stops at excess $2$: a coefficient zero at a non-stabilizer point no longer gives an optimal decomposition there.

## Evidence

`attacks/round52-first-rungs/27-referee-17.md`, Section 1.8 (Proposition 27.1, general proof and the $b=3$ cross-check).

## History

- 2026-11-21 created in round 52 by referee line 27 (check of line 17).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-12-02 refereed by agent E's fresh referee (claim S33460, PR 48): `01-referee-S33460-S33461.md`, verdict Correct on every clause. Following its remark R1, [[S33341]] moved from `related` to `uses`, because the last clause rests on it.
