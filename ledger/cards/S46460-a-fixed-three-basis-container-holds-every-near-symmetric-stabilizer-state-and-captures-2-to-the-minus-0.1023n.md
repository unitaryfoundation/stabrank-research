---
id: S46460
aliases: [S46460]
kind: theorem
title: a fixed three-basis container U_r holds every stabilizer state of defect at most r/8 and captures at most 6/(1-2 eps_0) 2^(-D(r/n||1-F) n); near-symmetric lists of any length capture at most 7 2^(-0.1023n)
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S44260-mixed-lists
uses: [S43700]
related: [S44260, S46260, S46300, S46462]
proofs: [attacks/auto-S44260-mixed-lists/README.md#01-agent-mixed]
referees: [attacks/auto-S44260-mixed-lists/referees.md#02-referee-s46460]
superseded_by:
tags: [T-state, capture, approximate-rank, symmetric-subspace, lower-bound]
lean:
statement_sha: c959d7cb6683b63c
---

## Statement

Let $F=\cos^2(\pi/8)$, $t_n=|T\rangle^{\otimes n}$, $\mathrm{cap}_V=\|P_Vt_n\|^2$, and let the total-spin defect be as in [[S43700]]. For $\sigma\in\{X,Y,Z\}$ and $x\in\{0,1\}^n$ let $|x\rangle_\sigma$ be the tensor product of $\sigma$-eigenvectors. For an integer $0\le r<n/6$ let $K_r=\{x:|x|\le r\text{ or }|x|\ge n-r\}$, $H^\sigma_r=\mathrm{span}\{|x\rangle_\sigma:x\in K_r\}$, $U_r=H^X_r+H^Y_r+H^Z_r$, $\epsilon_0=2\binom n{\le r}2^{-n/2}$ and $D(\rho\|p)$ the binary relative entropy (base 2).

1. Let $n\ge6$ and let $J\le n/64$ be an integer, $r=8J$. Every stabilizer state of defect at most $J$ lies in $H^\sigma_r$ for some $\sigma$; so every span of such states, of any length, lies in $U_r$.
2. If moreover $\epsilon_0<\frac12$ and $\rho=r/n<1-F$, then $\mathrm{cap}_{U_r}\le\frac{6}{1-2\epsilon_0}2^{-D(\rho\|1-F)n}$.
3. For $n\ge300$, every span of stabilizer states of defect at most $n/80$ (any number of them) has $\mathrm{cap}\le7\cdot2^{-0.0137n}$, and every span of stabilizer states of defect at most $n/240$ has $\mathrm{cap}\le7\cdot2^{-0.1023n}$.

## Description

Improves [[S46260]] part 1, which gives exponent $0.0175$ at defect $n/240$ and no exponential bound at defect $n/80$. No symmetrisation: $U_r$ is one fixed subspace, independent of the list.

**Proof** (`README.md#01-agent-mixed`, Lemma 1.1, Theorem 1.2, Corollary 1.3).
- *Container.* [[S43700]](3) makes a state of defect at most $J\le n/64$ a $\sigma$-basis GHZ block on all but $8J$ qubits, so its $\sigma$-support lies in $K_r$.
- *Frame inequality.* The three orthonormal families $\{|x\rangle_\sigma:x\in K_r\}$ have cross Gram blocks of norm at most $\epsilon_0$ (mutually unbiased bases), so $\|P_{U_r}x\|^2\le\frac1{1-2\epsilon_0}\sum_\sigma\|P_{H^\sigma_r}x\|^2$.
- *Tails.* $\|P_{H^\sigma_r}t_n\|^2$ is the probability that $\mathrm{Bin}(n,1-p_\sigma)\in K_r$, with $p_X=p_Y=F$, $p_Z=\frac12$. Chernoff bounds each of the six tails by $2^{-D(\rho\|1-F)n}$.
- *Constants.* $D(1/10\|1-F)=0.013763$ and $D(1/30\|1-F)=0.102374$, and $\epsilon_0\le2^{-8}$ for $n\ge300$.

## Evidence

Proof file above.

## History

- 2026-12-07 proved by agent B (claim S44260, run 91, PR 192, ids S46460-S46499).
- 2026-12-07 refereed by a fresh-context referee (`02-referee-S46460.md`): Correct. The referee recomputed every constant. The hypotheses $n\ge6$, integer $J$, $\epsilon_0<\frac12$ and $\rho<1-F$ that the referee asked for are in the Statement. Status refereed.
