---
id: S41647
aliases: [S41647]
kind: proposition
title: properties of the robust regularised stabilizer rank chi~^flat - TR_chi iff chi~^flat > 1 (TE is chi~^flat(T) > 1), subadditive, power-multiplicative, monotone under rank-nonincreasing contractions, bounded below by 2^(-j) phi^flat
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S0001, S0040, S41561, S41568, S41640]
related: [S41583, S41575, S41577, S41643, S41658, S41651]
proofs: [attacks/round64-spectral-point/12-tiny-radius-spectral.md]
referees: [attacks/round64-spectral-point/31-referee-lines-12-13.md]
superseded_by:
tags: [T-state, approximate-rank, robust-regularisation, lower-bound, round64]
lean:
statement_sha: 00a882d67305c40e
---

## Statement

Let $\tilde\chi^\flat$, $\phi^\flat$, $\mathrm{TR}_\chi$ and $V_j$ be as in [[S41640]], and $\tilde\chi(\Psi)=\lim_N\chi(\Psi^{\otimes N})^{1/N}$. For nonzero vectors $\Psi,\Psi'$ on qubits:

1. $1\le\tilde\chi^\flat(\Psi)\le\tilde\chi(\Psi)$, and for unit $\Psi$: $\mathrm{TR}_\chi(\Psi)$ holds if and only if $\tilde\chi^\flat(\Psi)>1$. In particular $\tilde\chi^\flat(T)>1$ if and only if there are $B>0$ and $c'>0$ with $\chi_{2^{-BN}}(T^{\otimes N})\ge2^{c'N}$ for all $N\ge1$.
2. If $\rho''>\tilde\chi^\flat(\Psi)$ and $\Psi$ is a unit vector, then for every $B$: $\chi_{2^{-BN}}(\Psi^{\otimes N})\le\rho''^N$ for all large $N$.
3. $\tilde\chi^\flat$ is invariant under nonzero scalars, submultiplicative ($\tilde\chi^\flat(\Psi\otimes\Psi')\le\tilde\chi^\flat(\Psi)\tilde\chi^\flat(\Psi')$), power-multiplicative ($\tilde\chi^\flat(\Psi^{\otimes m})=\tilde\chi^\flat(\Psi)^m$) and subadditive: $\tilde\chi^\flat(\Psi+\Psi')\le\tilde\chi^\flat(\Psi)+\tilde\chi^\flat(\Psi')$ for vectors on the same qubits with $\Psi+\Psi'\ne0$.
4. If $L$ is a linear map between qubit spaces with operator norm at most 1 and $\chi(Lv)\le\chi(v)$ for all $v$ (for instance a postselected stabilizer map), and $L\Psi\ne0$, then $\tilde\chi^\flat(L\Psi)\le\tilde\chi^\flat(\Psi)$.
5. If $\phi$ is a spectral point ([[S41561]]) with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$ and $\Psi\in V_j$, then $2^{-j}\phi^\flat(\Psi)\le\tilde\chi^\flat(\Psi)$.
6. If $\Psi$ is prepared exactly from a computational basis state by a Clifford circuit with $t\ge1$ $T$ gates, then $\tilde\chi^\flat(T)\ge\tilde\chi^\flat(\Psi)^{1/t}$.

## Description

What it says. At exponentially small radius the three losses that matter at constant radius disappear into the rate $B$: the postselection amplitude $\|L\Psi\|$ (item 4), the subsequence of $N$ (item 2), and, on the spectral side, the representative in the orbit ([[S41643]]). The conjecture TE ([[S41583]]) is the statement $\tilde\chi^\flat(T)>1$ (item 1, with $\rho=2^{c'}$), and by item 6 it follows from $\mathrm{TR}_\chi$ at one exact Clifford+$T$ state; [[S41658]] removes the restriction to Clifford+$T$ states. The chain is $2^{-j}\phi^\flat(\Psi)\le\tilde\chi^\flat(\Psi)\le\tilde\chi(\Psi)$.

Proof ideas.

- Item 1: for $\rho<1$ the set $\{\chi(U)\le\rho^N\}$ is $\{0\}$; for $\rho>\tilde\chi(\Psi)$ some $d^\chi_N$ vanishes. A level $\rho$ is robust with rate $B$ exactly when $\chi_{2^{-BN}}(\Psi^{\otimes N})>\rho^N$ for all $N$; "$<\rho^N$" against "$\le\rho^N$" is an arbitrarily small change of $\rho$.
- Item 2: the binomial transfer of [[S41643]] uses only subadditivity, submultiplicativity and scale invariance, all true for $\chi$. The one difference from the spectral case, $\chi(\Psi^{\otimes N_1})\le\rho^{N_1}$ at a single $N_1$, is handled directly.
- Item 3: as for $\phi^\flat$. For subadditivity the direct sum is realised with a flag qubit, $\Xi=|0\rangle\Psi+|1\rangle\Psi'$; the relative error of the block approximant of $\Xi^{\otimes N}$ does not depend on the two norms, so no non-stabilizer rescaling is needed. Projecting the flag on $\langle+|$ and item 4 give the sum.
- Item 4: $U'=\|L\Psi\|^{-N}L^{\otimes N}U$; the factor $\|L\Psi\|^{-N}$ changes $B$ by $\log_2(1/\|L\Psi\|)$ and not the level.
- Item 5: by [[S41568]] on $3jN$ qubits, $\chi(U)\le\rho^N$ implies $\phi(U)\le(2^j\rho)^N$.
- Item 6: gate teleportation gives a postselected stabilizer map $L$ with $LT^{\otimes t}=2^{-t/2}e^{i\theta}\Psi$ (standard; as in the proof of [[S41577]]); then items 4 and 3.

Limits. Nothing here decides whether $\tilde\chi^\flat(\Psi)>1$ for any $\Psi$. Unlike $\phi^\flat$, $\tilde\chi^\flat$ is not invariant under invertible local maps. By [[S41651]] the rate $B$ needed for a given $\rho$ is unbounded near stabilizer states.

## Evidence

`attacks/round64-spectral-point/12-tiny-radius-spectral.md`, Section 2.7 (Definition 2.9, Proposition 2.10).

## History

- 2026-11-26 created from `attacks/round64-spectral-point/12-tiny-radius-spectral.md` (round 64, wave 2, proposed id kept). Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, claim B3: Correct, all six items. Applied in the Statement: item 3 for sums requires $\Psi+\Psi'\ne0$, item 6 requires $t\ge1$, and TE is written out so that the open card [[S41583]] is not a dependency. Novelty unchecked.
