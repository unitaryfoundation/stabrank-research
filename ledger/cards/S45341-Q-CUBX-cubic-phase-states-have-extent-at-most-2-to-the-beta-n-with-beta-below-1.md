---
id: S45341
aliases: [S45341]
kind: question
title: Q CUBX - are there A and beta < 1 with xi(u_p) <= A 2^(beta n) for every cubic phase state u_p on n qubits
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S45100-cubic-phase-depth
uses: [S2301]
related: [S45100, S45340, S45342, S45103]
proofs: []
referees: []
superseded_by:
tags: [extent, phase-state, question, open]
lean:
statement_sha: 540d7596b97786aa
---

## Statement

Q CUBX: do there exist constants $A\ge1$ and $\beta<1$ such that for every $n$ and every $p:\mathbb F_2^n\to\mathbb F_2$ of degree at most $3$, the phase state $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$ has stabilizer extent ([[S2301]]) $\xi(u_p)\le A\,2^{\beta n}$?

## Description

**Link to the goals.** By [[S45342]], BWX ([[S45100]]) with constant $C<4$ answers CUBX yes, with $\beta=(C-1)/3$. So a family of cubic phase states with $\xi\ge2^{n-o(n)}$ (CUBX no) would force $C\ge4$ in BWX.
- BWX with $C\le4$ gives EXT_3 ([[S43110]]) through [[S45103]], and the goal [[S43105]] needs $C\le4.2635$ in [[S45103]].
- So a negative answer leaves the BWX route to [[S43105]] only the window $C\in[4,4.2635]$, and EXT_3 only at $C=4$.
- A positive answer is evidence for BWX with $C<4$, not a proof of it.

**Trivial bounds.** $1\le\xi(u_p)\le2^n$, the upper bound from the computational-basis expansion. Also $\xi\ge1/F$ with $F$ the stabilizer fidelity.

**Known families.** $|{\rm CCZ}\rangle^{\otimes m}$ has $\xi=2^{\alpha n}$ with $\alpha=\frac13\log_2\frac{16}9\approx0.277$. We know no cubic family with a proven $\xi\ge2^{\alpha n}$ for $\alpha>0.277$. Liu–Winter (arXiv:2010.13817) give only lower bounds on $F$ for phase states, and $\xi=1/F$ for Clifford+CCZ lattice states.

**Heuristic.** A random cubic has correlation about $2^{-n/2}$ with every quadratic phase, which suggests $F\approx2^{-n/2}$ on full-support stabilizer states and $\alpha\ge1/2$ through $\xi\ge1/F$. That is not proved for all affine supports, and says nothing about $\alpha$ near $1$.

## Evidence

None beyond the families above.

## History

- 2026-12-03 stated by agent B (claim S45100, PR 164, run 52).
