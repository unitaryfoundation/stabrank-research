---
id: S41575
aliases: [S41575]
kind: conjecture
title: Conj RG - robust strict gap - a spectral point with EPR values at most 2^(2/3) that stays above (2^j rho)^N on a delta-ball around Psi^N
status: stated
priority: normal
date: 2026-11-26
round: attacks/round64-spectral-point
uses: [S41561]
related: [S41565, S41568, S41578, S0023, S0040]
proofs: []
referees: []
superseded_by:
tags: [asymptotic-spectrum, tensor, T-state, lower-bound, approximate-rank, open, round64]
lean:
statement_sha: a236ff785616dd92
---

## Statement

There are a finite party set $S\supseteq\{A,B,C\}$, a spectral point $\phi$ on $S$ ([[S41561]]) with $\phi(E_{AB}),\phi(E_{BC}),\phi(E_{CA})\le2^{2/3}$, an integer $j\ge1$, a unit vector $\Psi\in V_j$ and reals $\rho>1$, $0<\delta<1$ such that $\phi(U)\ge(2^j\rho)^N$ for every $N\ge1$ and every $U\in V_{jN}$ with $\|U-\Psi^{\otimes N}\|\le\delta$.

## Description

The robust form of the strict-gap point [[S41565]] (which is the case $N=1$, $U=\Psi$). It implies an exponential lower bound on the approximate stabilizer rank of $T^{\otimes m}$ at constant $\delta$ ([[S41576]]).

It does not follow from [[S41565]] by any argument found in `attacks/round64-spectral-point/02-approximate-rank.md`. The reasons, in short: $\phi$ is invariant under scalars and local invertible maps, so it does not see that an error is small; an exact gap is a property of an orbit and a robust gap a property of a point (in the two-party model with $\phi$ the matrix rank, a state with a skew Schmidt spectrum has the exact gap and not the robust one); and tensor powers preserve values of $\phi$ exactly while degrading closeness. Lower semicontinuity of $\phi$ gives a ball at $N=1$ only.

Constraints. Sparsification gives $\chi_\delta(\Psi^{\otimes N})\le\xi(\Psi)^N/\delta^2$ with $\xi$ the stabilizer extent, so RG forces $\rho\le\xi(\Psi)$. By [[S41578]] no minorant of $\log_2\phi$ built from marginal entropies can prove RG.

What would prove it: a scale-invariant function $E\le\log_2\phi$ with $E(U')\ge E(U)-\epsilon(\delta)n-K$ on $\delta$-balls of $n$-qubit tensors, $\epsilon(\delta)\to0$, and $E(\Psi^{\otimes N})\ge(j+\gamma)N$ (Section 4 of the note). The quantum functionals have such an $E$ but it never exceeds $n/3$.

## Evidence

`attacks/round64-spectral-point/02-approximate-rank.md`, Sections 2 to 4.

## Attempts

- 2026-11-26 `attacks/round64-spectral-point/02-approximate-rank.md` **barrier**: tried to derive RG from the exact gap [[S41565]] through a continuous entropic minorant (the mechanism that makes quantum functionals robust); every minorant linear in the marginal entropies is at most $n/3$ ([[S41578]]), so this route cannot see the gap.
- 2026-11-26 `attacks/round64-spectral-point/02-approximate-rank.md` **stalled**: restriction of the approximant to a tensor of known value (certificates cap at $2^{n/3}$; generic neighbours of a unit tensor have subrank of order $\sqrt D$), exactification by stabilizer maps (circular, or cost $2^n$ by twirling), and separation by covariants (no control of degree); Section 3.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **partial**: weakened the radius from constant to $2^{-BN}$: the tiny-radius gap $\mathrm{TR}_\phi(\Psi)$ ([[S41640]]) is the strict gap $\phi^\flat(\Psi)>2^j$ for the robust regularisation, a monotone, subadditive, submultiplicative, power-multiplicative functional below $\phi$ ([[S41643]]); it is an orbit property, holds generically or nowhere in $V_j$, and implies TE ([[S41658]]).
  Every explicitly known spectral point is exponentially lower semicontinuous with an explicit rate ([[S41650]]), and the two-party model has a sharp threshold $B^*$ with no $B$ uniform in the witness ([[S41648]]). The axioms give no lower bound on $\phi^\flat$: neither a proof nor a countermodel at every exponential radius.
- 2026-11-26 `attacks/round64-spectral-point/12-tiny-radius-spectral.md` **stalled**: at radius $2^{-BN}$: Hadamard products at a phase-state witness (the inverse factor is near a product tensor, where $\phi$ has no upper bound); exact recovery of $\Psi^{\otimes N}$ from a neighbour by sums of local maps, or splitting a neighbour into near-copies (square-root loss for generic neighbours); covariants (the axioms bound the degree of separating equations by $e(D/\gamma)^N$ but not their normalisation, and in the determinantal model minimal degree certifies only a doubly exponential radius); a Liouville bound for sublevel sets of asymptotic rank (needs heights).
  A proof uniform in the spectral point would give asymptotic subrank $n^{1-\eta}$ on an open set of tensors (pointer, Proposition 3.9, not refereed, not carded), so a proof must use low stabilizer rank or the particular $\phi$.

## History

- 2026-11-26 created after an attempt to extend Liu–Zhou to approximate rank.
