---
id: S45102
aliases: [S45102]
kind: theorem
title: reduction - BWX (S45100) implies quasi-polynomial rank-extent S_opt(k) <= 2^(O(log^2 k)) via Seysen-reduced bases of stabilizer span lattices, hence EXT_gamma (S39565) for every gamma > 0
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S39565-barnes-wall-reduction
uses: [S0001, S2301, S45101]
assumes: [S45100]
concludes: [S39565]
related: [S42120, S41811]
proofs: [attacks/auto-S39565-barnes-wall-reduction/README.md#02-reduction]
referees: [attacks/auto-S39565-barnes-wall-reduction/referees.md#04-referee-s45102]
superseded_by:
tags: [reduction, rank-extent, lattice]
lean:
statement_sha: 4f2487b8479c9f34
---

## Statement

For $d\ge1$ let $\sigma(d)$ be the least number such that every lattice of rank $d$ in a Euclidean space has a basis $(b_i)$ whose dual basis $(\hat b_i)$ satisfies $\|b_i\|\|\hat b_i\|\le\sigma(d)$ for all $i$, and let $\bar\sigma(d)=\max_{d'\le d}\sigma(d')$. Suppose [[S45100]] holds with constants $(A,C)$. Then for every $k\ge1$, every $n$ and every nonzero $v\in(\mathbb C^2)^{\otimes n}$ with $\chi(v)\le k$,
$$\xi(v)\le4k^2A\,\bar\sigma(2k)^{2C+2}\,\|v\|^2 .$$
Since $\sigma(d)\le\exp(c\log^2d)$ (Seysen 1993), this gives $\log_2\mathcal S_{\rm opt}(k)=O(\log^2k)$, and so [[S39565]] holds for every $\gamma\in(0,\frac12)$.

## Description

**Proof** (`02-reduction.md`). NORM-BASED.
- **The lattice.** Let $W$ be the span of a linearly independent list of $k'\le k$ stabilizer states. Multiply the states by phases so that they lie in $L_n$ ([[S45101]] part 3). The $\mathbb Z$-span $M$ of these vectors and $i$ times them is a lattice of rank $2k'$ in $W$, with real inner product $\mathrm{Re}\langle\cdot|\cdot\rangle$.
- **Minima.** $M\subseteq L_n$ gives minimum at least 1 ([[S45101]] part 1). The norm-1 generators span $W$, so every nonzero dual vector has norm at least 1.
- **Basis.** A basis as in the definition of $\sigma$ then has $1\le\|b_i\|,\|\hat b_i\|\le\sigma$.
- **Expansion.** Expand $v=\sum_i\mathrm{Re}\langle\hat b_i|v\rangle\,b_i$ and use that $\xi^{1/2}$ is a norm, together with BWX on each $b_i$.

**External input.** Seysen's theorem: M. Seysen, *Simultaneous reduction of a lattice basis and its reciprocal basis*, Combinatorica 13 (1993) 363–376. It gives $\max_i\|b_i\|\|\hat b_i\|\le\exp(O(\log^2d))$. The displayed inequality holds without it; only the corollary uses it.

**Stronger form.** [[S45103]] replaces the Seysen basis by Babai rounding and gets a polynomial bound. This card stays as the first form of the reduction.

**Reading.** BWX is needed only for lattice vectors of norm at most $\bar\sigma(2k)$. A quasi-polynomial form of BWX gives the same conclusion. Only polynomial rank-extent ([[S42120]]) would need more.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S39565, PR 158).
- 2026-12-03 refereed: Correct (`04-referee-S45102.md`, fresh-context referee). The referee checked BWX in the form stated in `02-reduction.md`, as it could not open S45100. The prover confirmed that the `## Statement` of S45100 is the same: constants $A,C\ge1$ with $\xi(b)\le A\|b\|^{2C}$ for all $n$ and all nonzero $b\in L_n$. The title's "every gamma > 0" means every $\gamma\in(0,\frac12)$, as in the Statement.
