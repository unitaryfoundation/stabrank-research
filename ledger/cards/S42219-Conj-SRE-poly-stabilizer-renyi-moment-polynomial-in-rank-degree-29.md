---
id: S42219
aliases: [S42219]
kind: conjecture
title: Conj SRE_poly - the stabilizer Renyi moment is polynomial in the rank, Psi_2(f) >= chi(f)^(-29) / A
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42219-sre-polynomial
uses: [S0001, S41400]
related: [S42122, S42120, S41166, S41401, S41480, S41810]
proofs: []
referees: []
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, conjecture, open, T-state, exponent]
lean:
statement_sha: 571d1ead7bee21b0
---

## Statement

There is a constant $A\ge1$ such that every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, satisfies $\Psi_2(|f\rangle)\ge A^{-1}\chi(|f\rangle)^{-29}$, with $\Psi_2$ the second stabilizer Renyi moment of [[S41400]] and $\chi$ the stabilizer rank of [[S0001]].

## Description

It settles the exact goal [[S41810]] ([[S42220]]): $\Psi_2$ is multiplicative with $\Psi_2(T)=\frac34$, and $\log_2(4/3)/29=0.01431>0.014$. Any degree up to $29.6$ would do; 29 is the largest integer.

Where it sits:
- The degree must be at least $\log_2(686/65)=3.3997$, by the calibration family of [[S41480]](2) (rank $\le2^k$, $\Psi_2=(65/686)^k$). So the window is $[3.40,29.6]$.
- The best unconditional bound is subexponential, $\Psi_2\ge2^{-4\sqrt{2sL_s}-8}$ ([[S41401]](1)). [[S41166]] (SRE_gamma) asks for $2^{-Cs^\gamma}$ with $\gamma<\frac12$; this card asks for the polynomial version with an explicit degree.
- It is the analogue of [[S42122]] (rank-extent of degree 16) for $\Psi_2$ in place of the extent. Neither is known to imply the other: through $\Psi_2\ge F^4$ ([[S41400]](4)) and $F\ge\xi^{-1}$ ([[S41480]](3)), [[S42122]] gives only degree 64. The margin is wider here because $\log_2(4/3)=0.415$ against $\log_2\xi(T)=0.228$.
- $\Psi_2$ is explicit: of degree 4 in $f$ and 4 in $\bar f$ (a 4-copy Bell projector, [[S41165]]), with no minimisation over decompositions.
- Restricted to $f=T^{\otimes N}$ it says $c_T\ge\log_2(4/3)/29=0.01431$, the goal with a slightly larger constant; its content beyond the goal is its universality over all states.

Not refuted. A tensor-power refutation from a base $g$ needs $\log_2\Psi_2(g)^{-1}>29c_g$, where $c_g=\lim_kk^{-1}\log_2\chi(g^{\otimes k})$. For $g=T$ this is $c_T<0.01431$, which is open (the best proved bound is $c_T>0.0134620$, [[S41816]]). So the most natural candidate refutation is a failure of the goal itself.

## Evidence

`attacks/auto-S42219-sre-polynomial/README.md#01-reduction`, Corollary B and Remarks 2 and 3.

## History

- 2026-12-02 stated by agent E (claim S42219, PR 78).
- 2026-12-02 Description corrected after the referees of [[S42220]]: the "Not refuted" paragraph had assumed $\chi(g^{\otimes k})=\chi(g)^k$ (referee b, Issue 1); "incomparable" changed to "neither is known to imply the other", and $F\ge\xi^{-1}$ is now cited to [[S41480]](3) (both referees).
