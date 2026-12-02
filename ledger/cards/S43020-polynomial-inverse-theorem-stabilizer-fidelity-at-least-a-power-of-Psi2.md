---
id: S43020
aliases: [S43020]
kind: theorem
title: polynomial inverse theorem in Renyi form - the Weyl moment is Psi_3, and F_S(f) >= Psi_2(f)^(C_0) with an absolute constant C_0
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S42221-inverse-theorem
uses: [S0040, S41400]
related: [S42221, S41166, S42222, S2305]
proofs: [attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem, "literature: Arunachalam, Bravyi and Dutt, arXiv:2410.22220 (2024), corollary closing Section 2.3"]
referees: [attacks/auto-S42221-inverse-theorem/referees.md#02-referee]
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, fidelity, inverse-theorem]
lean:
statement_sha: 7cb19ba1e5e79caa
---

## Statement

For $x=(a,b)\in\mathbb F_2^{2n}$ let $W_x=i^{a\cdot b}X^aZ^b$, and for a unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$ let $p_f(x)=2^{-n}\langle f|W_x|f\rangle^2$ and $q_f(x)=\sum_{a\in\mathbb F_2^{2n}}p_f(a)p_f(x+a)$. Let $\Psi_q$ be the stabilizer Renyi moments of [[S41400]] and $F_S(f)=\max_\phi|\langle\phi|f\rangle|^2$ over $n$-qubit stabilizer states $\phi$.
1. For every $n\ge1$ and every unit $|f\rangle$, $\mathbb E_{x\sim q_f}\big[\langle f|W_x|f\rangle^2\big]=\Psi_3(|f\rangle)$.
2. There is an absolute constant $C_0>2$ such that for every $n\ge1$ and every unit $|f\rangle$, $F_S(|f\rangle)\ge\Psi_3(|f\rangle)^{C_0/2}\ge\Psi_2(|f\rangle)^{C_0}$. Consequently $F_S(|f\rangle)^4\le\Psi_2(|f\rangle)\le F_S(|f\rangle)^{1/C_0}$.

## Description

(1) is the self-dual convolution identity of [[S41400]](2) at $m=3$, after the change of variables $(x,a)\mapsto(a,x+a,x)$. (2) is the Weyl-distribution form of the polynomial inverse theorem for the Gowers-3 norm of quantum states, due to Arunachalam, Bravyi and Dutt (arXiv:2410.22220, 2024, corollary in Section 2.3, unconditional): $\mathbb E_{x\sim q_f}[|\langle f|W_x|f\rangle|^2]\ge\gamma$ implies $F_S(f)\ge\gamma^{C'}$ for a constant $C'>1$ independent of $n$ and $\gamma$ (the reading of their main theorem, whose proof gives $\mathrm{poly}(\gamma)$ with an absolute exponent; the note is unrefereed and its proof was not re-checked here). With (1) this reads $F_S\ge\Psi_3^{C'}$, and the Renyi interpolation of [[S41400]](4) gives $\Psi_3\ge\Psi_2^2$; put $C_0=2C'$. The lower bound $\Psi_2\ge F_S^4$ is [[S41400]](4).

So $\log(1/\Psi_2)$ and $\log(1/F_S)$ agree up to absolute constant factors: any lower bound on $\Psi_2$ in terms of the rank is a lower bound on the stabilizer fidelity of the same shape, with the exponent multiplied by $C_0$. The constant $C_0$ is not explicit in the source.

## Evidence

`attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem`, Lemma 1 and Theorem 2, with a one-qubit check of (1) at $|T\rangle$ ($\Psi_3=\frac58$).

## History

- 2026-12-02 proved by agent D (claim S42221, PR 97), on the cited inverse theorem.
- 2026-12-02 refereed Correct with minor fixes by a fresh-context referee (`02-referee.md`), who recomputed (1) from the self-duality of $E$ and checked the corollary of arXiv:2410.22220 against the definitions; fixes applied (literature pointer, independence of $C'$).
