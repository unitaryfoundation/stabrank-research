---
id: S42201
aliases: [S42201]
kind: proposition
title: a nonzero homogeneous sextic vanishes at every n-qubit stabilizer state, for every n (from the 6-copy anti-identity of Gross-Nezami-Walter)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42007-symmetric-rank-methods
uses: [S0001]
assumes: []
concludes: []
related: [S42200, S42204]
proofs: [attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md, "literature: Gross, Nezami, Walter, Schur-Weyl duality for the Clifford group with applications, arXiv:1712.08628 (anti-identity on six copies, stabilizer testing)"]
referees: [attacks/auto-S42007-symmetric-rank-methods/05-referee-A.md, attacks/auto-S42007-symmetric-rank-methods/06-referee-B.md]
superseded_by:
tags: [polynomial-method, fat-points, stabilizer-testing]
lean:
statement_sha: 62bce76315007e7a
---

## Statement

Let $O=J-I$ on $\mathbb F_2^6$ ($Ox=x+|x|\mathbf 1$), and for $n\ge1$ let $R(O)$ act on $(\mathbb C^{2^n})^{\otimes6}\cong\mathbb C^{\mathbb F_2^{n\times6}}$ by $R(O)|X\rangle=|XO^{\mathsf T}\rangle$. Then $R(O)\,s^{\otimes6}=s^{\otimes6}$ for every $n$-qubit stabilizer state $s$, and there is $\phi$ such that the sextic form $g(\psi)=\langle\phi|(R(O)-I)|\psi^{\otimes6}\rangle$ on $\mathbb C^{2^n}$ is nonzero. In particular a nonzero form of degree $6$ vanishes on all $n$-qubit stabilizer states.

## Description

What it says. The least degree $t^*(n)$ of a nonzero form vanishing on the stabilizer states satisfies $t^*(n)\le6$ for every $n$, whereas the count $|\mathrm{Stab}_n|=2^{n^2/2+O(n)}$ against $\dim\mathrm{Sym}^t$ would only give $t^*\lesssim n/2$. Since stabilizer states are a 3-design, $t^*\ge4$; by the fourth-moment formula of Zhu, Kueng, Grassl, Gross (both Clifford irreducibles of $\mathrm{Sym}^4$ get positive weight) $t^*\ge5$ (`03-directional-degree.md`, Proposition 2.2; not part of this Statement). Whether $t^*=6$ is open here.

Relation to the literature. $R(O)s^{\otimes t}=s^{\otimes t}$ for stochastic orthogonal $O$ is a theorem of Gross, Nezami and Walter, and the six-copy anti-identity is the operator behind their stabilizer test; the holomorphic sextic is an immediate corollary. The card records it because [[S42200]] needs forms vanishing to high order at stabilizer points, and this one shows the degrees involved are small.

Proof. `03-directional-degree.md`, Proposition 2.3 (self-contained): $O$ is an involution preserving Hamming weight mod 4, so the phase $i^{\sum_ac_a|X_a|+2\sum_{a<b}c_{ab}X_a\cdot X_b}$ and the affine support of $s^{\otimes6}$ are invariant; nonvanishing at $n=1$ from the coefficient $u_0u_1(u_1^4-u_0^4)$ of $|100000\rangle$, whose zeros are exactly the six one-qubit stabilizer points, and for $n>1$ by placing the other qubits in $|0\rangle$.

## Evidence

`attacks/auto-S42007-symmetric-rank-methods/03-directional-degree.md`, Section 2.

## History

- 2026-12-02 created by agent E (pull request 19). Novelty: a corollary of Gross-Nezami-Walter; not claimed as new.
- 2026-12-02 refereed: Correct by two independent fresh-context referees (`05-referee-A.md`, `06-referee-B.md`), both checking the self-contained proof without relying on GNW.
