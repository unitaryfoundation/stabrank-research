---
id: S44620
aliases: [S44620]
kind: theorem
title: stabilizer overlaps are 0 or 2^(-D/2) times an 8th root of unity, D obeys the triangle inequality, and independent lists of diameter Delta have Gram lambda_min >= 2^(-2 m Delta) m^(-5m/2)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43822-n-independent-floor
uses: [S0001, S42229]
related: [S43822, S43742, S1365]
proofs: [attacks/auto-S43822-n-independent-floor/README.md#01-floor]
referees: [attacks/auto-S43822-n-independent-floor/referees.md#02-referee-s44620]
superseded_by:
tags: [conditioning, stabilizer-geometry]
lean:
statement_sha: cc9495c220e0d5dc
---

## Statement

For unit stabilizer states $\phi,\psi$ on $n$ qubits let $D(\phi,\psi)=n-\dim(L_\phi\cap L_\psi)$, where $L_\phi\subset\mathbb F_2^{2n}$ is the stabilizer group of $\phi$ modulo phases, as in [[S42229]]. Let $\omega=e^{i\pi/4}$.

1. $|\langle\phi|\psi\rangle|^2\in\{0,2^{-D(\phi,\psi)}\}$, and $D(\phi_1,\phi_3)\le D(\phi_1,\phi_2)+D(\phi_2,\phi_3)$.
2. Every unit stabilizer state can be multiplied by a phase so that, for any two rephased states, $\langle\phi|\psi\rangle\in\{0\}\cup\{2^{-D(\phi,\psi)/2}\omega^e:e\in\mathbb Z\}$.
3. If $\phi_1,\dots,\phi_m$ are linearly independent unit stabilizer states with $D(\phi_i,\phi_j)\le\Delta$ for all $i,j$, with $\Delta\ge0$ an integer, then their Gram matrix has $\lambda_{\min}\ge2^{-2m\Delta}m^{-5m/2}$, for every $n$.

## Description

**Proof** (`attacks/auto-S43822-n-independent-floor/README.md#01-floor`, Lemmas 1 and 2).
- (1): $|\langle\phi|\psi\rangle|^2=\mathrm{tr}(\Pi_\phi\Pi_\psi)$ is $2^{-n}$ times a character sum over $L_\phi\cap L_\psi$. The triangle inequality is a dimension count for intersections.
- (2): in the standard form $2^{-r/2}\sum_{x\in A}i^{\ell(x)}(-1)^{q(x)}|x\rangle$, the scaled overlap $2^{(r+s)/2}\langle\phi|\psi\rangle$ is a Gaussian integer of squared modulus a power of $2$, hence $i^a(1+i)^m$.
- (3): with the phases of (2), $M=2^{\Delta/2}G$ has entries in $\mathbb Z[\omega]$. The norm of $\det M$ from $\mathbb Q(\omega)$ is a nonzero integer, and each conjugate is bounded by Hadamard's inequality. So $|\det G|\ge2^{-2m\Delta}m^{-3m/2}$, and $\lambda_{\min}\ge\det G/m^{m-1}$.

**Use.** (3) is the local step of the $n$-independent floor S44621. It is singly exponential at bounded diameter. Compare [[S1365]](i): the product basis $\{|0\rangle,|+\rangle\}^{\otimes n}$ has $\lambda_{\min}=(1-2^{-1/2})^n$ at $m=2^n$ and $\Delta=n$, far above the bound.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S43822, PR 144); awaiting a referee.
- 2026-12-03 fresh-context referee `02-referee-S44620.md`: Correct, with no required fixes.
  - It re-derived parts 1 to 3 and checked $m=1$ and the pairs $|0\rangle,|+\rangle$, $|+\rangle,|{+i}\rangle$ and $|0\rangle,|1\rangle$.
  - Optional fixes applied in the proof file: the character argument is written with $gh\propto I$ and the cocycle remark, Dehaene–De Moor Theorem 5 is cited, and the letter clash is noted.
  - It also pointed out a free sharpening, now in the proof file: $\det M$ is real and complex conjugation is an embedding, so $\lambda_{\min}\ge2^{-m\Delta}m^{-3m/2+1}$. The Statement keeps the weaker bound.
  - Status set to refereed.
