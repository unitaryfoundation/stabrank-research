---
id: S41643
aliases: [S41643]
kind: proposition
title: the robust regularisation phi^flat of a spectral point is monotone under local maps, normalised, submultiplicative, power-multiplicative and subadditive, with 1 <= phi^flat <= phi
status: refereed
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561, S41640]
related: [S41575, S41565, S41568, S41647, S41658, S41650]
proofs: [attacks/round64-spectral-point/12-tiny-radius-spectral.md]
referees: [attacks/round64-spectral-point/31-referee-lines-12-13.md]
superseded_by:
tags: [asymptotic-spectrum, tensor, robust-regularisation, approximate-rank, round64]
lean:
statement_sha: 34b5cb4ddf123c04
---

## Statement

Let $\phi$ be a spectral point ([[S41561]]) on a party set containing $A,B,C$ and $\phi^\flat$ its robust regularisation ([[S41640]]). A *local map* is $L=L_A\otimes L_B\otimes L_C$ with arbitrary linear maps $L_X:V_X\to V'_X$. For all nonzero three-party tensors $\Psi,\Psi'$:

1. (monotone) $\phi^\flat(L\Psi)\le\phi^\flat(\Psi)$ for every local map $L$ with $L\Psi\ne0$; in particular $\phi^\flat$ is invariant under invertible local maps and nonzero scalars;
2. (normalised) $\phi^\flat=1$ on nonzero product vectors, and $1\le\phi^\flat(\Psi)\le\phi(\Psi)$;
3. (submultiplicative) $\phi^\flat(\Psi\otimes\Psi')\le\phi^\flat(\Psi)\,\phi^\flat(\Psi')$;
4. (power-multiplicative) $\phi^\flat(\Psi^{\otimes m})=\phi^\flat(\Psi)^m$ for every $m\ge1$;
5. (subadditive) $\phi^\flat(\Psi\oplus\Psi')\le\phi^\flat(\Psi)+\phi^\flat(\Psi')$, and $\phi^\flat(\Psi+\Psi')\le\phi^\flat(\Psi)+\phi^\flat(\Psi')$ when $\Psi,\Psi'$ lie in a common space and $\Psi+\Psi'\ne0$.

## Description

What it says. The largest level that stays excluded on balls of radius $2^{-BN}$ around tensor powers is itself a functional with the formal properties of a spectral point, except that multiplicativity and additivity are only known as inequalities. These five properties are all that the rank bound [[S41568]] uses (Lemma 2.7 of the pointer), so $\chi(\psi)\ge2^{-n/3}\phi^\flat(\psi)$ whenever $\phi$ has EPR values at most $2^{2/3}$, and the tiny-radius target $\mathrm{TR}_\phi(\Psi)$ of [[S41640]] is exactly the strict-gap hypothesis ([[S41565]]) with $\phi^\flat$ in place of $\phi$: $\mathrm{TR}_\phi(\Psi)$ holds if and only if $\phi^\flat(\Psi)>2^j$ (Theorem 2.8 of the pointer). By item 1 this is a property of the orbit of $\Psi$ under invertible local maps, in contrast with the constant-radius gap [[S41575]], which is a property of the point.

Proof ideas.

- Item 1: for a minimiser $U$ of $d_N(\Psi,b)$, $U'=\|L\Psi\|^{-N}L^{\otimes N}U$ has $\phi(U')\le\phi(U)$ and distance at most $\kappa^Nd_N(\Psi,b)$ from $\widehat{L\Psi}^{\otimes N}$, $\kappa=\|L\|/\|L\Psi\|$. The loss $\log_2\kappa$ goes into the rate $B$, not into the level (Lemma 2.1).
- Binomial transfer (Lemma 2.3, Corollary 2.4): from one approximant $U_1$ of $\Psi^{\otimes N_1}$ with error $\epsilon$, expanding $(U_1+E_1)^{\otimes M}$ and keeping the terms with at most $K$ factors $E_1$ gives error $3^M\epsilon^{K+1}$ at value $b^{N_1M}2^M(2(a/b)^{N_1})^K$. Hence for every $b''>\phi^\flat(\Psi)$ and every $B$: $d_N(\hat\Psi,b'')\le2^{-BN}$ for all large $N$.
- Items 3 and 4: tensor two approximants; for 4, the sublevel sets at $(\Psi^{\otimes m},b^m,M)$ and $(\Psi,b,mM)$ coincide, and non-robustness is a statement about $\sup_N$, so multiples of $m$ suffice.
- Item 5: $(\Psi\oplus\Psi')^{\otimes N}$ is an orthogonal sum of $2^N$ blocks $\Psi^{\otimes S}\otimes\Psi'^{\otimes S^c}$; approximate each block, keeping the factors with fewer than $\eta N$ copies exact, and let $\eta\to0$. The fold map $x\oplus y\mapsto x+y$ and item 1 give the statement for sums.

The mechanism to remember: because the excess over $\phi^\flat$ is available at every rate $B$, large coefficients in an identity between tensors cost a constant in $B$ and nothing in the level. This is what makes the sublevel sets Zariski closed ([[S41658]]).

Limits. The axioms give $\phi^\flat\le\phi$ and nothing in the other direction. Open (pointer): whether $\phi^\flat$ is supermultiplicative or superadditive, whether $(\phi^\flat)^\flat=\phi^\flat$, whether every spectral point has $\phi^\flat=\phi$ (true for the explicit ones, [[S41650]]), and even whether $\phi^\flat(E_{AB})=\phi(E_{AB})$ and $\phi^\flat(G)=2$ for an abstract $\phi$. The stabilizer analogue is [[S41647]].

## Evidence

`attacks/round64-spectral-point/12-tiny-radius-spectral.md`, Sections 2.1 to 2.5 (Lemmas 2.1, 2.3, Corollaries 2.2, 2.4, Proposition 2.6, Lemma 2.7, Theorem 2.8).

## History

- 2026-11-26 created from `attacks/round64-spectral-point/12-tiny-radius-spectral.md` (round 64, wave 2, proposed id kept; the proposed lemma cards S41641, S41642, S41644, S41645 are folded into the Description). Referee `attacks/round64-spectral-point/31-referee-lines-12-13.md`, claims B1 (Lemma 2.3, Corollary 2.4) and B2 (Proposition 2.6): Correct; subadditivity cross-checked by direct expansion. The referee's remark that item 5 for sums needs $\Psi+\Psi'\ne0$ is applied in the Statement. Lemma 2.7 and Theorem 2.8 were not refereed separately. Novelty unchecked.
