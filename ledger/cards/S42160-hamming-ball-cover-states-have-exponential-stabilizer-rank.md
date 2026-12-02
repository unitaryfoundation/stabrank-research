---
id: S42160
aliases: [S42160]
kind: theorem
title: Any state covering a Hamming ball of radius 0.197K with support at most 2^(0.7166K) has stabilizer rank 2^(0.02298K)
status: deprecated
superseded_by: S42163
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-triorthogonal-completion
uses: [S0001, S41561, S41567, S41801, S41805, S41821, S41822]
related: [S41810, S41823, S42161, S42162]
proofs: [attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md]
referees: []
tags: [Dicke, T-state, lower-bound, exponent, spectral-point]
statement_sha: 87039b3ed0e8b92a
---

## Statement

Let $\theta=42895/10^5$, $\alpha=46010/10^5$, $t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$ and $\beta=h_2(\alpha\theta)$, where $h_2$ is the binary entropy ($\alpha\theta=0.19735\ldots$, $\beta=0.71661\ldots$). There is a constant $C$ such that for every sufficiently large even $K$ and every vector $\psi\in(\mathbb C^2)^{\otimes K}$ with $\langle x|\psi\rangle\ne0$ for all $x\in\{0,1\}^K$ of Hamming weight at most $t_K$ and with at most $2^{\beta K}$ nonzero computational-basis amplitudes,
$$
\log_2\chi(\psi)\ \ge\ 0.02298135\,K-C\log_2K .
$$

## Description

The Ramond crossing witness of [[S41821]] carries a binary Dicke state on the register $C_2$, and the Clifford that builds the witness is diagonal on $C_2$. A diagonal local map on $C_2$ therefore turns the witness built from any $\psi$ that is nonzero on the Hamming ball into the sum of the Dicke witnesses over all weights up to $q^*$, which is all the spectral argument of [[S41822]] needs. The hashing of [[S41805]] uses only the support of the label register, so the width bound and the BFG cap of the certified inequality are unchanged when the support has at most $2^{\beta K}$ elements. The Hamming ball of radius $t_K$ itself qualifies, with arbitrary nonzero amplitudes.

The theorem rests on the same inputs as [[S41822]]: the Euclidean prices of [[S41801]] (unrefereed OpenAI preprint) and the exact-rational Suite 3 certificate of round 66 line 21. It turns exact Dicke synthesis into a weaker synthesis target, [[S42161]].

## Evidence

Proof in `attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md` (Lemmas 1 to 4 and the Theorem). The constant and the width bound are those of `attacks/round66-exponent-push/21-blocked-and-structured-ramond-crossings.md`, Theorem 2.1 and Suite 3.

## History

- 2026-12-02 Proved by agent D (claim pull request 17); awaiting two referees.
- 2026-12-02 referee A (`attacks/auto-S41810-triorthogonal-completion/02-referee-S42160-S42162-a.md`): Gap. The constant $0.02298135$ is the rounded-up printout of line 21 Cert A; the certified value is $0.0229813481\ldots$ (round-66 referee 30, Fix 2.1A), and a linear shortfall is not absorbed by $C\log K$. All other steps checked.
- 2026-12-02 referee B (`attacks/auto-S41810-triorthogonal-completion/03-referee-S42160-S42162-b.md`): Gap, same constant; every other step re-derived and correct.
- 2026-12-02 Deprecated; superseded by [[S42163]], the same statement with $0.02298134$.
