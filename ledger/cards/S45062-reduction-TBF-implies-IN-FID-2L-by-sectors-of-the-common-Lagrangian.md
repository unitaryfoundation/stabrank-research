---
id: S45062
aliases: [S45062]
kind: theorem
title: reduction - a positive answer to TBF (S45060) with constants A, C gives IN-FID-2L (S45061) with constants max(A,2), max(2,2C+1)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44540-two-lagrangian-in-span
uses: [S0001, S44620]
assumes: [S45060]
concludes: [S45061]
related: [S44540, S45063, S44860, S43461]
proofs: [attacks/auto-S44540-two-lagrangian-in-span/README.md#01-reduction]
referees: [attacks/auto-S44540-two-lagrangian-in-span/referees.md#02-referee-s45062]
superseded_by:
tags: [conditioning, stabilizer-geometry, reduction, NORM-BASED]
lean:
statement_sha: e9e1075c10979cc9
---

## Statement

If [[S45060]] has a positive answer with constants $(A,C)$, then [[S45061]] has a positive answer with constants $(\max(A,2),\max(2,2C+1))$: for all unit stabilizer states $s_1,\dots,s_k$ on $n$ qubits whose stabilizer groups modulo phases take at most two values, every unit vector $u$ in their span $W$ has $|\langle s|u\rangle|^2\ge\max(A,2)^{-1}k^{-\max(2,2C+1)}$ for some unit stabilizer state $s\in W$.

## Description

**Proof** (`attacks/auto-S44540-two-lagrangian-in-span/README.md#01-reduction`). NORM-BASED.
- One Lagrangian: the distinct rays are orthonormal, so $F\ge1/k$.
- Two Lagrangians $\Lambda_1\ne\Lambda_2$, $K=\Lambda_1\cap\Lambda_2$ of dimension $n-d$: the joint eigenspaces of $K$ (sectors, of dimension $2^d$) are orthogonal and each list state lies in one. Some met sector $\sigma$ carries $\|\Pi_\sigma u\|^2\ge1/k$, and $\Pi_\sigma u$ lies in the span $W_\sigma$ of the list states in $\sigma$. So $F_W(u)\ge\frac1kF_{W_\sigma}(w)$ with $w$ the normalised $\Pi_\sigma u$.
- Light sector ($a$ rays of $\Lambda_1$, $b$ of $\Lambda_2$, $4ab\le2^d$): by [[S44620]](1) the cross Gram block has entries of modulus at most $2^{-d/2}$ and norm at most $\frac12$, so the Gram is $\succeq\frac12I$ and some ray has fidelity at least $1/(2k)$ with $w$.
- Heavy sector ($2^d<4ab\le k^2$): a symplectic basis adapted to $\Lambda_1/K$ and $\Lambda_2/K$ gives a Clifford $U$ with $U\sigma=(\mathbb C^2)^{\otimes d}\otimes|0^{n-d}\rangle$, sending $\Lambda_1$-states to computational basis states and $\Lambda_2$-states to Hadamard basis states. So $UW_\sigma=V_{S,T}\otimes|0^{n-d}\rangle$, and TBF gives a stabilizer state in $W_\sigma$ with fidelity at least $A^{-1}2^{-Cd}\ge A^{-1}k^{-2C}$ with $w$.
- Constants: sectors with only one Lagrangian give $1/k^2$, light sectors $1/(2k^2)$, heavy sectors $A^{-1}k^{-2C-1}$.

**What it does not give.** TBF is open. The gap of the list itself is probably superpolynomially small for some pairs (see [[S45060]]), so the reduction moves the difficulty to the in-span stabilizer states of one Boolean cube. The converse is S45063.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S44540, PR 157); awaiting a referee.
- 2026-12-03 fresh-context referee `02-referee-S45062`: Correct, with no required fixes. It re-derived the sector decomposition (including $K=0$), the light-sector Gram bound, the symplectic basis extension, the Clifford and the images, and the constants for repeated states, $k=1$, $d=1$ and $ab=0$. Its optional remarks are applied: the $ab=0$ sectors give $1/k^2$ (bound unchanged), a sign is $\pm$, and $>$ became $\ge$. Status set to refereed.
