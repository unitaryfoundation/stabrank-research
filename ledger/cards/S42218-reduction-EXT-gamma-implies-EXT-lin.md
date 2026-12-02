---
id: S42218
aliases: [S42218]
kind: theorem
title: reduction - EXT_gamma (S39565) implies EXT_lin (S42216) with eps = (1/gamma - 2)/2 and every theta' > 0
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-linear-extent
uses: [S0001, S2301]
assumes: [S39565]
concludes: [S42216]
related: [S42121, S42126, S42217]
proofs: [attacks/auto-S42216-linear-extent/README.md#01-reductions]
referees: [attacks/auto-S42216-linear-extent/referees.md#04-referee-s42218]
superseded_by:
tags: [reduction, extent, rank-extent]
lean:
statement_sha: e4b8a2aea64413a3
---

## Statement

If Conjecture EXT_gamma ([[S39565]]) holds with constants $\gamma<\frac12$ and $C$, then Conjecture EXT_lin ([[S42216]]) holds with $\epsilon=\frac12(\frac1\gamma-2)$ and every $\theta'\in(0,\log_2(1/\cos^2\frac\pi8))$.

## Description

Proof (`01-reductions.md`, Theorem B). With this $\epsilon$, $(2+\epsilon)\gamma=\gamma+\frac12<1$. For $\chi(v)\le n^{2+\epsilon}$ put $k=\lfloor n^{2+\epsilon}\rfloor$. Then $\xi(v)\le\mathcal S_{\rm opt}(k)\|v\|^2\le2^{Cn^{\gamma+1/2}}\|v\|^2$, because $\mathcal S_{\rm opt}$ is nondecreasing, and $Cn^{\gamma+1/2}\le\theta'n$ for large $n$.

The hypothesis forces $\gamma>0$, since $\mathcal S_{\rm opt}$ is unbounded; and $\chi(v)$ is an integer, so $\chi(v)\le k$ directly. With [[S42121]] and [[S42126]], EXT_lin also follows from a positive answer to [[S42120]] and from [[S42125]]. The converse is not known: EXT_lin depends on the number of qubits and allows a linear exponent.

## Evidence

`attacks/auto-S42216-linear-extent/README.md#01-reductions`.

## History

- 2026-12-02 created by agent E (claim S42216, pull request 75).
- 2026-12-02 refereed: Correct by a fresh-context referee (`04-referee-S42218.md`), with wording issues only: $\gamma>0$ is implicit but forced by the hypothesis; S42120 is a question, so the remark should say "a positive answer"; monotonicity of $\mathcal S_{\rm opt}$ is not needed. All are fixed in the Description.
