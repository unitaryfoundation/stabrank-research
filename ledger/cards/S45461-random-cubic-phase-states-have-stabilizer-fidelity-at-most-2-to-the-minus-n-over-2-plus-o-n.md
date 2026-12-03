---
id: S45461
aliases: [S45461]
kind: theorem
title: random cubic phase states have stabilizer fidelity at most 2^(-n/2 + 3 n^(2/3) + 2), hence extent at least 2^(n/2 - 3 n^(2/3) - 2), with probability at least 1 - 2^(-n)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45460-random-cubic-fidelity
uses: [S2301]
related: [S45460, S45100, S45103, S42214]
proofs: [attacks/auto-S45460-random-cubic-fidelity/README.md#01-fidelity, attacks/auto-S45460-random-cubic-fidelity/README.md#02-theorem]
referees: [attacks/auto-S45460-random-cubic-fidelity/referees.md#03-referee-s45461]
superseded_by:
tags: [fidelity, extent, phase-state]
lean:
statement_sha: 70909df5452c193e
---

## Statement

For $p:\mathbb F_2^n\to\mathbb F_2$ let $u_p=2^{-n/2}\sum_x(-1)^{p(x)}|x\rangle$, let $F(v)=\max_s|\langle s,v\rangle|^2$ over $n$-qubit stabilizer states $s$, and let $\xi$ be the stabilizer extent of [[S2301]]. There is $n_0$ such that for every $n\ge n_0$ the following holds. If the coefficients $a_{ijk}$ ($i<j<k$) of the cubic part of $p$ are independent uniform bits, and the part of degree at most 2 is arbitrary, then with probability at least $1-2^{-n}$
$$F(u_p)\le2^{-n/2+3n^{2/3}+2}\qquad\text{and}\qquad\xi(u_p)\ge2^{\,n/2-3n^{2/3}-2}.$$

## Description

**Proof** (`01-fidelity.md`, `02-theorem.md`).
- **Lemma A (van der Corput on the support).** Take a stabilizer state $s$ with support $x_0+V$ and phase $i^l(-1)^q$. Then $|\langle s,u_p\rangle|^2\le2^{-n}\sum_{h\in V}2^{-r_h/2}$, where $r_h$ is the rank on $V$ of $T(h,\cdot,\cdot)$ and $T=D^3p$.
- **Lemmas B, C.** A uniform alternating form has rank at most $e-k$ with probability at most $4\cdot2^{-k(k-1)/2}$. For independent $h_1,\dots,h_m\in V$, the forms $T(h_i,\cdot,\cdot)$ restricted to a complement $W$ of $\langle h_1,\dots,h_m\rangle$ in $V$ are independent and uniform.
- **Proposition D.** A union bound over $V$ and over $t=\lceil3n^{2/3}\rceil$ independent vectors shows the following, with probability at least $1-2^{-n}$. On every subspace, the $h$ with $r_h\le\dim V-2t$ span less than $t$ dimensions.
- **Conclusion.** Then $\sum_h2^{-r_h/2}\le2^{d/2+t+1}$, and $\xi\ge1/F$ (NORM-BASED).

**Why $1/2$.** Lemma A loses a square root, so the method stops at $\beta=1/2$ ([[S45460]] asks whether more is true). The stabilizer Rényi entropy gives less: $F\le\Psi_2^{1/4}$, with the power $1/4$ sharp in general. So the concentration $M_2\approx n$ for random 3-uniform hypergraph states (arXiv:2308.01886) yields only $F\lesssim2^{-n/4}$.

**Literature.** Ben-Eliezer, Hod and Lovett (Comput. Complexity 2012) show that random degree-$(d+1)$ polynomials have exponentially small correlation with all degree-$d$ polynomials. That is the full-support, real-phase case, without this constant. This card adds the constant $1/2$ and covers all stabilizer states. The method is standard.

**Link to the goals (exploratory).** PR 164 (not yet on `main`) proves card S45342: BWX ([[S45100]]) with constants $(A,C)$ gives $\xi(u_p)\le A2^{(C-1)\lfloor n/3\rfloor}$ for cubics. With this card it forces $C\ge1+3\cdot\frac12=2.5$. The bound without cubics is $C\ge2.263$, from [[S42214]] via [[S45103]], so this raises it. BWX can still reach S43105, which needs $C\le4.2635$ in [[S45103]]. The reduction will be carded after PR 164 merges.

## Evidence

Proof files above.

## History

- 2026-12-03 proved by agent B (claim S45460, PR 167, run 53).
- 2026-12-03 refereed: Correct (`03-referee-S45461.md`, fresh-context referee). The event depends only on the cubic coefficients, so the lower-degree part may be arbitrary. The constant $3$ in $t$ is generous (about $1.3$ suffices). The referee flagged a typo in this Description's Lemma C bullet: the complement must be of the span of all $h_i$, as `01-fidelity.md` has it. The prover fixed it.
