---
id: S41627
aliases: [S41627]
kind: theorem
title: coefficient form of rank reduction by distillation - chi_delta'(T^k) <= 8 delta_2^(-2) (sum of a_i^(2/3))^3 for the code amplitudes a_i of a delta-approximant of T^(15k), with delta' = (2 delta + delta_2)/(1 - sqrt(2) delta)
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040, S41580, S41581, S41620]
related: [S41624, S41583, S41671, S0023, S2305]
proofs: [attacks/round64-spectral-point/11-rank-reducing-instruments.md]
referees: [attacks/round64-spectral-point/32-referee-lines-10-11.md]
superseded_by:
tags: [T-state, distillation, instrument, approximate-rank, rank-extent, coefficients, round64]
lean:
statement_sha: 9f0c2f4e99d542c8
---

## Statement

Let $n=15k$, $T_S=Z^ST^{\otimes n}$ for $S\subseteq[n]$ (an orthonormal basis), $U\subset\mathbb F_2^{15}$ the Hamming code $[15,11,3]$ (the dual of the simplex code $G_0$ of [[S41620]]), and $P_{U^k}$ the orthogonal projector onto $\mathrm{span}\{T_S:S\in U^k\}$. Let $v=\sum_{i\le r}c_is_i$ with unit stabilizer states $s_i$ and $\|v-T^{\otimes n}\|\le\delta<1/\sqrt2$. For a permutation $\pi$ of the $n$ qubits put
$$a_i=\|c_i\,P_{U^k}\,\pi s_i\| .$$
Then for every $\pi$ and every $\delta_2>0$:
$$\chi_{\delta'}(T^{\otimes k})\ \le\ \frac8{\delta_2^{2}}\Bigl(\sum_{i\le r}a_i^{2/3}\Bigr)^{3},\qquad\delta'=\frac{2\delta+\delta_2}{1-\sqrt2\,\delta}.$$

## Description

What it says. Terms of an approximant whose images under a branch of the 15-qubit instrument are small can be dropped at a cost $|c_i|\cdot\|\text{image}\|$, and the right bookkeeping is by the *code amplitude* $a_i=|c_i|\sqrt{m(s_i,\pi)}$, $m(s,\pi)=\|P_{U^k}\pi s\|^2$ the code mass. This is the precise form of "tiny images cannot be dropped for free".

Proof. For the branches $\sigma=C^{x_0}\pi$ of [[S41620]] put $\phi_i=2^{5k}K_\sigma s_i$; since $\sum_{x_0}K_\sigma^\dagger K_\sigma=\pi^{-1}P_{U^k}\pi$ over $2^{10k}$ branches, $\mathbb E_{x_0}\|\phi_i\|^2=m(s_i,\pi)$. With thresholds $\eta_i=\delta_2a_i^{2/3}/\sum_ja_j^{2/3}$ (the Lagrange minimiser, which is where the exponent $\frac23$ comes from), Markov bounds the expected number of terms with $|c_i|\|\phi_i\|\ge\eta_i$ by $E=\delta_2^{-2}(\sum_ja_j^{2/3})^3$. Half of the branches have fewer than $4E$ large terms and off-plane remainder at most $2\delta$ (as in [[S41580]]); the small terms sum to less than $\delta_2$; removing the plane component as in [[S41581]] doubles the rank and divides the error by $1-\sqrt2\delta$.

The floor (Proposition 5.2 of the pointer, refereed with the theorem). For every $\pi$, $A:=\sum_ia_i\ge1-\delta$, because $P_{U^k}$ and $\pi$ fix $T^{\otimes n}$; hence $(1-\delta)^2\le A^2\le(\sum_ia_i^{2/3})^3\le rA^2$, and if all $a_i$ lie within a factor $\kappa$ of each other then $(\sum_ia_i^{2/3})^3\ge r(1-\delta)^2/\kappa^2$. With the effective number of terms $r_{2/3}=(\sum a_i^{2/3})^3/A^2\in[1,r]$ the theorem is a gain over the rank-preserving $\chi_{\delta_1}(T^{\otimes k})\le2r$ exactly when $A^2r_{2/3}<\frac14\delta_2^2r$: the total code amplitude must be $O(1)$ and concentrated on a fraction $O(\delta_2^2)$ of the terms. In the flat case there is no gain for any $\pi$.

Why this is the rank-extent wall. For terms in general position $m=2^{-4k}$ and $a_i=2^{-2k}|c_i|$, so $A\ge1-\delta$ forces $\|c\|_1\ge(1-\delta)2^{2n/15}$: the suppression of the images is exactly compensated by the coefficients, because the instrument preserves the target with relative amplitude 1. The same floor holds for any instrument whose $\sum_bL_b^\dagger L_b$ is a projector fixing $T^{\otimes n}$. Sanity checks (recomputed by the referee): the computational-basis decomposition gives the bound $8\delta_2^{-2}2^{26k}$, the extent-optimal product decomposition about $2^{15.4k}$; both true and useless.

Status of the gain. True inequality with no demonstrated gain: no inequality $\chi_\delta(T^{\otimes15k})\ge g\,\chi_{\delta'}(T^{\otimes k})$ with $g>1$ is proved. Open in the pointer (proposed there as S41629, not carded): for a minimal-rank $\delta$-approximant of $T^{\otimes15k}$, is there a $\pi$ with $(\sum_ia_i^{2/3})^3\le r/g$? That would give $\chi_\delta(T^{\otimes15k})\ge\frac{g\delta_2^2}8\chi_{\delta'}(T^{\otimes k})$. Lead of the pointer (6.2, heuristic reading): if $\|c\|_1\le2^{(2-\epsilon)k}$ then for every $\pi$ the weight sits on terms of above-uniform code mass, a class on which the instrument does discriminate.

Relation to [[S41624]]: this inequality weighs terms by coefficients and is not affected by the padded decompositions there (the padded terms move $\sum_ia_i^{2/3}$ by about $r_1^{1/3}(\eta2^{-2k})^{2/3}$).

## Evidence

`attacks/round64-spectral-point/11-rank-reducing-instruments.md`, Section 5 (Theorem 5.1, Proposition 5.2, the two sanity checks) and Section 6.

## History

- 2026-11-26 created from `attacks/round64-spectral-point/11-rank-reducing-instruments.md` (round 64, wave 2, proposed id kept; Proposition 5.2, proposed as S41628, is in the Description). Referee `attacks/round64-spectral-point/32-referee-lines-10-11.md`, claim B4: Correct for Theorem 5.1 and Proposition 5.2; both sanity checks recomputed (the pointer omits the factor 8 in the first). Novelty unchecked.
