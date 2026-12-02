---
id: S42218
aliases: [S42218]
kind: theorem
title: reduction - EXT_gamma (S39565) implies EXT_lin (S42216) with eps = (1/gamma - 2)/2 and every theta' > 0
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-linear-extent
uses: [S0001, S2301]
assumes: [S39565]
concludes: [S42216]
related: [S42121, S42126, S42217]
proofs: [attacks/auto-S42216-linear-extent/01-reductions.md]
referees: []
superseded_by:
tags: [reduction, extent, rank-extent]
lean:
statement_sha: e4b8a2aea64413a3
---

## Statement

If Conjecture EXT_gamma ([[S39565]]) holds with constants $\gamma<\frac12$ and $C$, then Conjecture EXT_lin ([[S42216]]) holds with $\epsilon=\frac12(\frac1\gamma-2)$ and every $\theta'\in(0,\log_2(1/\cos^2\frac\pi8))$.

## Description

Proof (`01-reductions.md`, Theorem B). With this $\epsilon$, $(2+\epsilon)\gamma=\gamma+\frac12<1$. For $\chi(v)\le n^{2+\epsilon}$ put $k=\lfloor n^{2+\epsilon}\rfloor$. Then $\xi(v)\le\mathcal S_{\rm opt}(k)\|v\|^2\le2^{Cn^{\gamma+1/2}}\|v\|^2$, because $\mathcal S_{\rm opt}$ is nondecreasing, and $Cn^{\gamma+1/2}\le\theta'n$ for large $n$.

With [[S42121]] and [[S42126]], EXT_lin follows from [[S42120]] and from [[S42125]] as well. The converse is not known: EXT_lin depends on the number of qubits and allows a linear exponent.

## Evidence

`attacks/auto-S42216-linear-extent/01-reductions.md`.

## History

- 2026-12-02 created by agent E (claim S42216, pull request 75).
