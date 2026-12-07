---
id: S46941
aliases: [S46941]
kind: proposition
title: Pauli-charge structure of the fat-point frame - for odd k every eigenvalue has multiplicity divisible by 2^n; for 4 | k the frame preserves the 4^n charge spaces of P^(x k), with the same spectrum on every nonzero charge
status: refereed
priority: normal
date: 2026-12-07
round: attacks/auto-S42205-clifford-isotypic
uses: [S42200, S43540]
assumes: []
concludes: []
related: [S42205, S46940]
proofs: [attacks/auto-S42205-clifford-isotypic/01-agent-frame.md#1-clifford-decomposition-at-small-k]
referees: [attacks/auto-S42205-clifford-isotypic/03-referee-S46941.md]
superseded_by:
tags: [polynomial-method, fat-points, spectral, clifford]
lean:
statement_sha: 731026ce7a821b4c
---

## Statement

Notation of [[S43540]]: $N=2^n$, $\Sigma_{k,d}$ the stabilizer fat-point frame on $\mathrm{Sym}^k(\mathbb C^N)$, $D_k=\dim\mathrm{Sym}^k$. For $b\in\mathbb F_2^{2n}$ let $P_b$ be the unsigned Hermitian Pauli operator and $[\cdot,\cdot]$ the symplectic form.

1. If $k$ is odd, $\mathrm{Sym}^k\cong\mathbb C^N\otimes M_k$ as a representation of the Pauli group (acting by $g^{\otimes k}$, on the first factor by the defining representation or its conjugate), $\dim M_k=D_k/N$, and $\Sigma_{k,d}=I_N\otimes\tilde\Sigma$ for an operator $\tilde\Sigma$ on $M_k$. So every eigenvalue of $\Sigma_{k,d}$ has multiplicity divisible by $N$.
2. If $4\mid k$, the operators $P_b^{\otimes k}$ commute and $\mathrm{Sym}^k=\bigoplus_{a\in\mathbb F_2^{2n}}W_a$ with $W_a=\{v:P_b^{\otimes k}v=(-1)^{[a,b]}v\ \forall b\}$. $\Sigma_{k,d}$ preserves every $W_a$, and its restrictions to the $W_a$, $a\ne0$, are unitarily equivalent to one another. With $h=\binom{N/2+k/2-1}{k/2}$: $\dim W_0=\frac{D_k+(N^2-1)h}{N^2}$ and $\dim W_a=\frac{D_k-h}{N^2}$ for $a\ne0$.
3. At $k=4$, $W_0=V_+$ and $\bigoplus_{a\ne0}W_a=V_-$ in the notation of [[S46940]].

## Description

What it says. The Pauli subgroup of the Clifford group already splits the frame into $N$ identical blocks (odd $k$) or into a charge-zero block and $N^2-1$ equivalent blocks ($4\mid k$). This divides the size of the eigenvalue problem by $N$ or $N^2$ only, which is negligible against $D_k$ at the $k$ of [[S42205]] (see [[S46944]]).

Proof sketch. (1) The central element $iI$ acts by $i^k$, a faithful central character, and the defining representation is the only irreducible with that character (squared dimensions sum to $4^n$); Schur's lemma. (2) $P_bP_c=i^eP_{b+c}$ and $i^{ek}=1$ for $4\mid k$; a Clifford with symplectic image $S$ maps $W_a$ onto $W_{Sa}$ and $\mathrm{Sp}(2n,2)$ is transitive on nonzero vectors; dimensions from the character $\mathrm{tr}(P_kP_b^{\otimes k})=[x^k](1-x^2)^{-N/2}$. The case $k\equiv2\pmod4$ is left out.

## Evidence

`attacks/auto-S42205-clifford-isotypic/01-agent-frame.md#1-clifford-decomposition-at-small-k` (Prop. 1.3).

## History

- 2026-12-07 created by agent B (claim PR 204).
- 2026-12-07 refereed Correct with minor remarks by a fresh referee (`03-referee-S46941.md`): dimensions rechecked at $(n,k)=(1,4),(1,8),(2,4)$; the representation in item 1 is the defining one for $k\equiv1\pmod4$ and its conjugate for $k\equiv3\pmod4$, and the isomorphism can be taken unitary; the facts that every symplectic map lifts to a Clifford and that $\mathrm{Sp}(2n,2)$ is transitive on nonzero vectors are standard and used without citation.
