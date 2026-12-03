---
id: S45140
aliases: [S45140]
kind: conjecture
title: Conj TBF_1 - every unit vector of a span of computational and Hadamard basis states has fidelity at least c / dim V with a stabilizer state lying in that span
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S44540-css-two-basis
uses: [S0001]
related: [S44540, S43461, S44860]
proofs: []
referees: []
superseded_by:
tags: [conditioning, stabilizer-geometry, open]
lean:
statement_sha: 2d1a80489bac8441
---

## Statement

For $S,T\subseteq\mathbb F_2^d$ let $V_{S,T}=\mathrm{span}\{|x\rangle:x\in S\}+\mathrm{span}\{H^{\otimes d}|y\rangle:y\in T\}\subseteq(\mathbb C^2)^{\otimes d}$. There is a constant $c>0$ such that for every $d\ge1$, all $S,T\subseteq\mathbb F_2^d$ with $V_{S,T}\ne0$ and every unit vector $w\in V_{S,T}$, some unit stabilizer state $s$ on $d$ qubits lying in $V_{S,T}$ has $|\langle s|w\rangle|^2\ge c/\dim V_{S,T}$.

## Description

**Why it matters.** It is the strongest form of in-span fidelity for spans of stabilizer states with two Lagrangians, which are the first case of [[S44540]] (IN-FID) beyond orthonormal lists. Since $\dim V_{S,T}\le2^d$, it gives the Boolean-cube question TBF (card S45060 of PR 157, pending, named here only) with $C=1$. By that pull request's reduction S45062, it gives IN-FID on lists with at most two Lagrangians with degree $3$.
- PR 153 (pending, named only) shows that general stabilizer lists need IN-FID degree at least $3.46$. So TBF$_1$ would separate the two-Lagrangian class from general lists.
- The two-dimensional spans $\{|x\rangle,H^{\otimes d}|y\rangle\}$ have $F=\frac12(1-2^{-d/2})$, so $c\le1$ is forced.

**Evidence** (`attacks/auto-S44540-css-two-basis/README.md`, runs 44-46; numerical, scripts not kept). All stabilizer states are enumerated ($1080$, $36720$, $2423520$ at $d=3,4,5$). Worst vectors were searched by soft-max descent, which gives only upper bounds on the true worst fidelity, with hill climbing over $(S,T)$.
- Least fidelity found: $0.34$, $0.16$ and $0.109$ at $d=3,4,5$.
- $\dim V\cdot F\ge0.75$ in every search ($\ge0.90$ at $d=4$ with $\dim V\ge4$; $\ge1.5$ in all $d=5$ trials).

**What does not explain it.**
- The list's own conditioning: Friedrichs gaps of full-span pairs fall faster than any power of $2^d$ (PR 157's notes). Yet at the list's worst direction some in-span stabilizer state has fidelity $0.59$ to $0.85$ (one-element removals of an ill-conditioned $d=4$ pair).
- CSS coset states alone: worst fidelities $0.117$ and $0.084$ at $d=3,4$.
- Orthonormal in-span stabilizer bases: none exists for about one random pair in five at $d=3$.
- The rescuing states at gap-bad vectors are mixed: CSS states whose support meets both $S$ and $S^c$, and two-point states on $S^c$. They are not stabilizer states of $\ell^2(S)$ or of $H^{\otimes d}\ell^2(T)$.

## History

- 2026-12-03 stated by agent E (claim S44540, PR 159).
