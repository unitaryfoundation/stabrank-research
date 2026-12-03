---
id: S43780
aliases: [S43780]
kind: theorem
title: The aligned fidelity a = max_m F_m is multiplicative for all states, is the exact tensor-power fidelity rate of real states, and gives FID_poly degree floors without alignment
status: refereed
date: 2026-12-02
round: attacks/auto-S43021-floor-state-powers
uses: [S0001, S0040]
related: [S43021, S43191, S43190, S43060, S42214, S43105, S43106]
proofs: [attacks/auto-S43021-floor-state-powers/README.md#01-aligned-fidelity-is-multiplicative]
referees: [attacks/auto-S43021-floor-state-powers/referees.md#02-referee-s43540]
superseded_by:
tags: [fidelity, multiplicativity, rank-extent, NORM-BASED]
lean:
statement_sha: 1a4e3a1faaa54b13
---

## Statement

For a unit vector $\psi\in(\mathbb C^2)^{\otimes n}$ and $0\le m\le n$, let $F_m(\psi)=2^{-m/2}\max_\Pi\langle\psi|\Pi|\psi\rangle$, the maximum taken over the stabilizer projectors $\Pi$ on $n$ qubits with $\mathrm{Tr}\,\Pi=2^m$. Thus $F_0=F$ is the stabilizer fidelity of [[S0040]]. Let $a(\psi)=\max_{0\le m\le n}F_m(\psi)$. Then:

1. $a(\phi\otimes\psi)=a(\phi)a(\psi)$ for all unit vectors $\phi,\psi$, on any numbers of qubits. In particular $F(\psi_1\otimes\cdots\otimes\psi_L)\le\prod_{j=1}^La(\psi_j)$.
2. $\max(F(\psi),2^{-n/2})\le a(\psi)\le1$.
3. $F(\psi\otimes\psi^*)\ge a(\psi)^2$. If $\psi^*=e^{i\gamma}C\psi$ for some Clifford unitary $C$ and phase $\gamma$ (for instance, if $\psi$ has real amplitudes), then $F(\psi^{\otimes 2L})=a(\psi)^{2L}$ for every $L\ge1$, and $F(\psi^{\otimes L})^{1/L}\to a(\psi)$.
4. If constants $A$ and $C$ satisfy $F(f)\ge A^{-1}\chi(f)^{-C}$ for every unit vector $f$, with $\chi$ the stabilizer rank of [[S0001]], then $C\ge\log_2(1/a(\psi))/\log_2\chi(\psi)$ for every unit vector $\psi$ with $\chi(\psi)\ge2$.

## Description

What it says:
- Part 1 strips the hypothesis from the multiplicativity theorem of Bravyi, Browne, Calpin, Campbell, Gosset and Howard (arXiv:1808.00128, Theorem 5). There, fidelity is multiplicative on aligned states ($F_m\le F_0$ for all $m$). In general, the maximum $a$ of the whole profile $F_m$ is exactly multiplicative.
- Part 3 shows that $a$ is the true per-copy fidelity rate whenever $\psi$ is Clifford-equivalent to its complex conjugate. In fact $F(\psi\otimes\psi^*)=a(\psi)^2$ for every $\psi$, by parts 1 and 3, since $a(\psi^*)=a(\psi)$.

Why it matters: part 4 is a tool for lower bounds on the degree of FID_poly ([[S43021]]). The goal [[S43105]] needs degree at most $3.26$ on that route (FID_3, [[S43106]]).
- The floor $\log_2(8/3)$ of [[S43191]] rests on alignment, which the rank-2 floor state of [[S43190]] has because $F\ge1/4$.
- A floor that rests on alignment can use only states known to be aligned, for example states with $F\ge1/4$ or on at most 3 qubits. Corollaries 3 and 4 of the paper give sufficient conditions.
- Part 4 needs no alignment. Any state with $a(\psi)<\chi(\psi)^{-1.415}$ would raise the floor.
- Since $a$ is multiplicative, a product $\phi\otimes\psi$ beats its better factor only if $\chi(\phi\otimes\psi)<\chi(\phi)\chi(\psi)$.

The proofs are the paper's proofs of Theorem 5 (eqs. 142–146) and Lemma 10 (eqs. 147–149), read with $a$ in place of $F_0$. The structure theorem they use is the bipartite normal form of stabilizer projectors (their Corollary 2, from Bravyi, Fattal and Gottesman).

Search on 5 qubits: rank 3 would need $a<0.2111$ there. The best found was $a=0.349$, a negative and non-exhaustive search, recorded in the notes.

Novelty: the literature search found multiplicativity only for aligned states (arXiv:1808.00128), for products of single-qubit states, including mixed ones (arXiv:2307.08258), and non-multiplicativity of the extent (arXiv:2007.04363). It found neither the general multiplicativity of $a$ nor the exact rate in part 3. The argument is a direct reading of arXiv:1808.00128.

## Evidence

`attacks/auto-S43021-floor-state-powers/README.md#01-aligned-fidelity-is-multiplicative`, Theorem 1.1 and its proof.

## History

- 2026-12-02 proved by agent A (claim S43021, PR 116), first under the provisional id S43540. It was renumbered to S43780 before merging, because PR 115 had already used S43540–S43542 on `main`. The referee report is headed with the provisional id and was left unedited.
- 2026-12-02 refereed: one fresh-context referee, Correct with minor fixes (`attacks/auto-S43021-floor-state-powers/referees.md#02-referee-s43540`). The fixes, both to the Description, are applied: products beat their better factor only when the rank drops, and the alignment conditions of the paper are sufficient, not necessary. The referee did not check the novelty claim. The Statement is unchanged.
