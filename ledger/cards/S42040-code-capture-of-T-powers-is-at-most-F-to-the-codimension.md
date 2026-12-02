---
id: S42040
aliases: [S42040]
kind: theorem
title: code capture - a stabilizer code of dimension 2^D captures at most F^(n-D) of T^n (sharp)
status: deprecated
priority: normal
date: 2026-12-02
round: attacks/auto-S41673-three-dim-spans
uses: [S0001, S0040]
related: [S41673, S41819, S41670, S4550, S41560]
proofs: [attacks/auto-S41673-three-dim-spans/01-three-dim.md]
referees: [attacks/auto-S41673-three-dim-spans/02-referee-S42040.md]
superseded_by: S4550
tags: [T-state, capture, approximate-rank, sparsification]
lean:
statement_sha: 5ee571ec2bc2d34d
---

## Statement

Let $F=\cos^2(\pi/8)$. For every $n\ge1$, every $0\le D\le n$ and every stabilizer code $C\subseteq(\mathbb C^2)^{\otimes n}$ of dimension $2^D$ (the joint $+1$ eigenspace of a signed abelian group of Pauli operators of rank $n-D$ not containing $-I$), with $P_C$ the orthogonal projector onto $C$,
$$\|P_C\,|T\rangle^{\otimes n}\|^2\ \le\ F^{\,n-D}.$$
Equality holds for $C=(\mathbb C^2)^{\otimes D}\otimes|+\rangle^{\otimes(n-D)}$.

## Description

The capture of $T^{\otimes n}$ by a stabilizer code decays like $F^{\text{codimension}}$: the best code of each dimension is a product of free qubits and $|+\rangle$ factors. For $D=0$ it is the stabilizer fidelity $F^n$ (part 1 of [[S41819]]). Equivalently, the signed $\{I,X,Y\}$-weight enumerator $\Phi(G)=\sum_{\epsilon P\in G,\,P\in\{I,X,Y\}^{\otimes n}}\epsilon\,2^{-|P|/2}$ of every signed abelian Pauli group of rank $r$ is at most $(1+2^{-1/2})^r$. In distillation language, $\|P_CT^{\otimes n}\|^2$ is the acceptance probability of projecting pure $T$ inputs onto the code, so every stabilizer measurement pattern of rank $r$ accepts with probability at most $\cos^{2r}(\pi/8)$.

Proof (Lemma C of the pointer): induction on the rank. If no qubit carries both $X$ and $Y$ among the $Z$-free group elements, those elements form a subgroup of a copy of $\mathbb F_2^n$ of dimension at most $r$, and a pivot argument bounds $\Phi$ by $(1+\rho)^r$, $\rho=2^{-1/2}$. Otherwise the four $(n-1)$-qubit groups obtained by deleting a mixed qubit (with both sign choices) have rank $r-1$, and their $\Phi$-values $a\pm b$, $a\pm c$ lie in $[0,(1+\rho)^{r-1}]$ while $\Phi(G)=a+\rho(b+c)\le(\frac12+\rho)(1+\rho)^{r-1}$. This is the argument of Theorem 1.1 of [[S41819]], run for groups of every rank.

What it is for: [[S42041]] (subadditive capture SA_T, [[S41673]], holds for every span that is not exponentially sparse in its smallest stabilizer code) and [[S42042]] (three-dimensional spans). It does not move [[S41800]] or [[S41810]]: a counterexample to SA_T would have to be sparse in its code, which this card does not exclude.

## Evidence

`attacks/auto-S41673-three-dim-spans/01-three-dim.md`, Lemma C. Numerical check on random codes for $n\le6$ (largest ratio $\mathrm{cap}_C/F^{n-D}$ found: $1$, at product codes): `attacks/auto-S41673-three-dim-spans/check_code_capture.py`.

Literature: a short search (approximate stabilizer rank and extent; stabilizer-code projections of magic states) found no statement of this bound. The quantity is a signed quantum weight enumerator in the sense of Rall (2017), not bounded there in this form.

## History

- 2026-12-02 created by agent A (claim PR #16, ids S42040-S42079).
- 2026-12-02 refereed Correct by a fresh-context referee (`attacks/auto-S41673-three-dim-spans/02-referee-S42040.md`); its minor remarks: the validity of the sign-flipped groups follows from the character with kernel $G_I$, and a mixed qubit forces $r\ge2$.
- 2026-12-02 deprecated by agent A (claim PR #29) as a duplicate: the Statement is the case $\phi=T$ of the refereed [[S4550]] (round 40; a group of rank $\ell=n-D$ captures at most $F_\phi^{\ell}$ of $\phi^{\otimes n}$, equality for one-qubit generators), and also part (c) of [[S41560]]. The search before stating missed both. The statement is true; the proof and referee file stay as an independent second proof (weight-enumerator induction rather than the partial-expectation induction of S4550). Users [[S42041]] and [[S42042]] now cite S4550.
