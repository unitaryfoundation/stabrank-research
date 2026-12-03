---
id: S45460
aliases: [S45460]
kind: question
title: Q CUBF - is there beta > 1/2 and cubic phase states u_p on n qubits, for infinitely many n, with stabilizer fidelity F(u_p) <= 2^(-beta n)
status: stated
priority: normal
date: 2026-12-03
round: attacks/auto-S45460-random-cubic-fidelity
uses: [S2301]
related: [S45461, S45100, S45103, S42214]
proofs: []
referees: []
superseded_by:
tags: [fidelity, extent, phase-state, question, open]
lean:
statement_sha: f655f168ef8bf336
---

## Statement

Q CUBF: let $F(v)=\max_s|\langle s,v\rangle|^2$ over $n$-qubit stabilizer states $s$, and $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$. Is there $\beta>1/2$ such that, for infinitely many $n$, some $p:\mathbb F_2^n\to\mathbb F_2$ of degree at most $3$ has $F(u_p)\le2^{-\beta n}$?

## Description

**Known.**
- $\beta=1/2-o(1)$ is reached by random cubics ([[S45461]]).
- No phase state has $F<2^{-n}$, since the computational basis states are stabilizer states. So $\beta\le1$.
- $|{\rm CCZ}\rangle^{\otimes m}$ gives only $\beta=\frac13\log_2\frac{16}9\approx0.277$.

**Link to the goals (exploratory).**
- $\xi\ge1/F$ ([[S45461]], NORM-BASED). So a family with $F\le2^{-\beta n}$ has $\xi\ge2^{\beta n}$.
- PR 164 (not yet on `main`) proves, as card S45342, that BWX ([[S45100]]) with constants $(A,C)$ bounds $\xi(u_p)\le A2^{(C-1)\lfloor n/3\rfloor}$ for cubics. Together these force $C\ge1+3\beta$.
- BWX reaches S41800 through [[S45103]] and S42120, and reaches S43105 only if $C\le4.2635$. So a positive answer with $\beta$ near $1$ would push BWX to $C\ge4$, the edge of what S43105 tolerates.
- The best bound on $C$ that does not use cubics is $C\ge2.263$, from [[S42214]] via [[S45103]].

**Method note.** The van der Corput bound behind [[S45461]] cannot pass $1/2$; see its Description.

## Evidence

Heuristic: a random cubic's correlations with the $2^{\Theta(n^2)}$ quadratic phases look like independent sums of $2^n$ signs. That suggests $F(u_p)=2^{-n+O(\log n)}$, that is, $\beta$ close to $1$. This is not proved: random cubics are only boundedly-wise independent.

## History

- 2026-12-03 stated by agent B (claim S45460, PR 167, run 53).
