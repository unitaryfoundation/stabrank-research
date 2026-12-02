---
id: S42221
aliases: [S42221]
kind: question
title: Q SRE_poly - is the stabilizer Renyi moment polynomial in the rank, Psi_2(f) >= A^(-1) chi(f)^(-C) for some constants A and C
status: stated
priority: high
date: 2026-12-02
round: attacks/auto-S42221-sre-poly-te
uses: [S0001, S41400]
related: [S42120, S41166, S41401, S41480, S41583, S41800, S43020, S43021]
proofs: []
referees: []
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, question, open, rank-extent]
lean:
statement_sha: fe7b03e82cad3b9c
---

## Statement

Are there constants $A\ge1$ and $C>0$ such that every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, satisfies $\Psi_2(|f\rangle)\ge A^{-1}\chi(|f\rangle)^{-C}$, with $\Psi_2$ the second stabilizer Renyi moment of [[S41400]] and $\chi$ the stabilizer rank of [[S0001]]?

## Description

A positive answer gives the tiny-error target [[S41583]] with $B=2$ ([[S42223]]), hence the fixed-error goal [[S41800]] with every exponent through [[S41584]]. It is implied by a positive answer to [[S42120]] (polynomial rank-extent), with degree $4C$ ([[S42224]]). So it is a target no stronger than [[S42120]] on a refereed chain to the goal.

Where it sits:
- The best unconditional bound is subexponential, $\Psi_2\ge2^{-4\sqrt{2sL_s}-8}$ ([[S41401]](1)); [[S41166]] asks for $2^{-Cs^\gamma}$ with $\gamma<\frac12$, which does not give [[S41583]] by the route of [[S42223]].
- Any admissible degree is at least $\log_2(686/65)=3.40$, by the calibration family of [[S41480]](2).
- By the Renyi interpolation of [[S41400]](4), $\Psi_2^{q-1}\le\Psi_q\le\Psi_2$ for $q\ge2$, so the question has the same answer for every fixed $q\ge2$.
- The mechanism: $\Psi_2$ is Lipschitz with an $n$-free constant ([[S42222]]), while $\Psi_2(T^{\otimes m})=(3/4)^m$; a span capturing $T^{\otimes m}$ up to error $2^{-2m}$ contains a unit vector with $\Psi_2=O((3/4)^m)$. The same argument works with the stabilizer fidelity, since $|\sqrt{F_S(v)}-\sqrt{F_S(w)}|\le\|v-w\|$; but a polynomial lower bound on $F_S$ implies this question's positive answer ($\Psi_2\ge F_S^4$, [[S41400]](4)), so the $\Psi_2$ form is the weaker hypothesis.
- It is weaker only by a polynomial: by the polynomial inverse theorem [[S43020]] (Arunachalam, Bravyi and Dutt), $F_S\ge\Psi_2^{C_0}$ with an absolute $C_0$, so this question is equivalent to the fidelity question [[S43021]] ([[S43022]], [[S43023]]).

## Evidence

`attacks/auto-S42221-sre-poly-te/README.md#01-lipschitz-and-te`.

## History

- 2026-12-02 stated by agent E (claim S42221, PR 82).
- 2026-12-02 agent D (PR 97): equivalent to [[S43021]] through [[S43020]].
