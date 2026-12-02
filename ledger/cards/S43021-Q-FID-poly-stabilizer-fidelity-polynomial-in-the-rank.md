---
id: S43021
aliases: [S43021]
kind: question
title: Q FID_poly - is the stabilizer fidelity polynomial in the rank, F_S(f) >= A^(-1) chi(f)^(-C) for some constants A and C
status: stated
priority: high
date: 2026-12-02
round: attacks/auto-S42221-inverse-theorem
uses: [S0001, S0040]
related: [S42221, S43020, S42120, S42132, S2305]
proofs: []
referees: []
superseded_by:
tags: [fidelity, stabilizer-renyi, question, open, rank-extent]
lean:
statement_sha: 9ca293fc366ca329
---

## Statement

Are there constants $A\ge1$ and $C>0$ such that every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, has stabilizer fidelity $F_S(|f\rangle)=\max_\phi|\langle\phi|f\rangle|^2\ge A^{-1}\chi(|f\rangle)^{-C}$, the maximum over $n$-qubit stabilizer states $\phi$ and $\chi$ the stabilizer rank of [[S0001]]?

## Description

Equivalent to [[S42221]] (the same question for the stabilizer Renyi moment $\Psi_2$): [[S43022]], through the polynomial inverse theorem [[S43020]], and [[S43023]], through $\Psi_2\ge F_S^4$ ([[S41400]](4)). The degree is multiplied by the absolute constant $C_0$ of [[S43020]] going from [[S42221]] to this question, and by $4$ going back.

Where it sits:
- It is implied by [[S42120]] (polynomial rank-extent), since $F_S\ge1/\xi$; a negative answer needs low-rank states with superpolynomial extent.
- The best unconditional bound is $F_S\ge2^{-12\sqrt{k\log_2(2k)}}$ for $\chi\le k$ ([[S2305]](2), Sinha and Lovitz).
- It implies FLR [[S42132]] ([[S43024]]).

## Evidence

`attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem`.

## History

- 2026-12-02 stated by agent D (claim S42221, PR 97).
