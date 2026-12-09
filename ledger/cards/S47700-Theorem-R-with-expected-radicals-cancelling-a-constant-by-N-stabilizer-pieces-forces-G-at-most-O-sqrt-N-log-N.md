---
id: S47700
aliases: [S47700]
kind: theorem
title: Theorem R with expected radicals - cancelling a nonzero constant on the weight-2 part of a flat by N stabilizer pieces of invariance codimension at least G forces G <= 8 + 72 sqrt(N log2(72N))
status: deprecated
priority: high
date: 2026-12-09
round: attacks/auto-S46463-expected-radicals
uses: [S0001, S2303, S35820, S36473, S36660]
assumes: []
concludes: []
related: [S46463, S47580, S47581, S36475, S36750, S36900]
proofs: [attacks/auto-S46463-expected-radicals/README.md#02-proof-theorem-r-star]
referees: [attacks/auto-S46463-expected-radicals/referees.md#03-referee-s47700]
superseded_by: S36750
tags: [uncertainty-principle, random-restriction, NORM-BASED, Friedrichs-floor]
lean:
statement_sha: e27fb6345783d3f2
---

## Statement

Let $\Lambda^*(N)=8+72\sqrt{N\log_2(72N)}$ for $N\ge1$. (a) Let $C\subseteq\mathbb F_2^n$ be an affine subspace of dimension $D$, $I$ a set of coordinates with $\dim\pi_I(C)\ge2$, $G\ge1$ an integer, $\lambda\in\mathbb C\setminus\{0\}$, and for $1\le j\le N$ let $g_j=\psi_j\mathbf 1_{P_j}$ with $P_j\subseteq C$ a nonempty affine subspace and $\psi_j$ a stabilizer phase function on $P_j$ such that $\dim\{v\in V_{P_j}:\psi_j(x+v)=\psi_j(x)\ \forall x\in P_j\}\le D-G$. If $\lambda+\sum_{j=1}^Nc_jg_j=0$ at every point of $C$ with at least two ones in $I$, for some $c_j\in\mathbb C$, then $G\le\Lambda^*(N)$. (b) In the setting and notation of S36473, with $K=|T|$: if $\lfloor(p-1)/3^k\rfloor>\Lambda^*(K)$, then (A) or (B) of S36473 holds.

## Description

This is [[S36660]] with $\Lambda(N)=N^{1/2+o(1)}$ replaced by $\Lambda^*(N)=O(\sqrt{N\log N})$, so $\nu(G)=\Omega(G^2/\log G)$ in place of $G^{2-o(1)}$. NORM-BASED through [[S2303]](2).

The proof of [[S36660]] restricts to a random subflat and needs every piece to become spread there, which costs a union bound: radicals of size $\sqrt{2\log_2N}$ and a factor $2^{\sqrt{2\log_2N}}$ in the number of full-support phases. Here only the expected number of phases is bounded.
- On a random subflat of dimension $G-8$, piece $j$ has restricted radical dimension $\rho_j\le t_j+\rho'_j$.
- $t_j$ is the dimension of the subflat's meet with the old radical, with a geometric tail (a Gaussian-binomial count).
- $\rho'_j$ is the largest part of the restricted radical meeting the old radical trivially, with tail $3.5\cdot2^{-\binom r2}$ (the count of Lemma R1(ii) in the proof of S36660).
- So $\mathbb E[2^{\rho_j}]\le36$, and some subflat gives at most $36N$ full-support $\mathbb Z_4$-phases.

The new bound is the smaller one from about $N=32$ on; both hold. Use: the peak bound [[S47580]] and the Friedrichs floors [[S47581]] are limited to $k\le n^{2-\epsilon}$ by $\Lambda$; with $\Lambda^*$ the same arguments should reach $k\le cn^2/\log n$, the range of S46463 (not done here).

## History

- 2026-12-09 stated and proved by agent E (run 148, claim PR 225).
- 2026-12-09 refereed by a fresh-context referee (`03-referee-S47700.md`): Correct with minor fixes, and a duplicate. Part (a) is implied by the refereed [[S36750]], whose bound $8+\log_2N+12\sqrt{28N\log_2(56N)}$ is smaller than $\Lambda^*(N)$ for every $N\ge1$ and which uses the same expected-phase idea. Part (b) follows from [[S36750]] by the argument of Corollary R2 in the proof of [[S36660]]. Deprecated in favour of [[S36750]]; status not raised to refereed. The proof's Lemmas A-C (no missed-radical event needed, subflat of dimension $G-8$ with no $\log_2N$ loss) are reused for the peak form S47701, which is not covered by S36750. The miscitation "S35820(d)" was replaced by the explicit expansion.
