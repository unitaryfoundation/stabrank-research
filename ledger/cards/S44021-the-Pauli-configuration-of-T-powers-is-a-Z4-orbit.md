---
id: S44021
aliases: [S44021]
kind: lemma
title: The Pauli configuration of T powers is a Z_4^b orbit - Lambda_G(T^b) equals sum over k in S of (tensor_j (|0> + i^(k_j)|1>)) x |k> x |k> up to invertible local maps, S the letter image of G in Z_4^b
status: deprecated
priority: normal
date: 2026-12-03
round: attacks/auto-S43146-koszul-floor
uses: [S0001, S41561]
assumes: []
concludes: []
related: [S43146, S43147, S43102]
proofs: [attacks/auto-S43146-koszul-floor/README.md#01-floor]
referees: []
superseded_by: S44023
tags: [T-state, tensor, asymptotic-spectrum, pauli-spectrum]
lean:
statement_sha: 36fb71f0553763bc
---

## Statement

For $b\ge1$ and $k\in\mathbb Z_4^b$ let $v_k=\bigotimes_{j=1}^b(|0\rangle+i^{k_j}|1\rangle)$, and for $S\subseteq\mathbb Z_4^b$ let $\Theta_S=\sum_{k\in S}(v_k)_A\otimes|k\rangle_B\otimes|k\rangle_C$. Let $\kappa$ send a $b$-qubit Pauli operator $\lambda\,\sigma_1\otimes\dots\otimes\sigma_b$ ($\lambda$ a scalar) to $k\in\mathbb Z_4^b$ with $k_j=0,1,2,3$ for $\sigma_j=I,Y,Z,X$. For every set $G$ of pairwise non-proportional $b$-qubit Paulis, $\kappa$ is injective on $G$, and $\Lambda_G(|T\rangle^{\otimes b})$ (as in [[S43146]]) equals $(X\otimes Y\otimes Z)\Theta_{\kappa(G)}$ for invertible linear maps $X,Y,Z$. Moreover $v_k=(\Delta^{k_1}\otimes\dots\otimes\Delta^{k_b})v_0$ with $\Delta=\mathrm{diag}(1,i)$.

## Description

**Proof** (`attacks/auto-S43146-koszul-floor/README.md#01-floor`, Section 2). With $\omega=e^{i\pi/4}$, each one-qubit Pauli sends $|T\rangle$ to a nonzero multiple of $|0\rangle+\omega i^{\kappa(\sigma)}|1\rangle$. The map $\mathrm{diag}(1,\omega)^{\otimes b}$ at $A$, a diagonal rescaling at $B$ and a relabelling of the bases of $B$ and $C$ finish the proof.

**Use.** CONF ([[S43146]]) is a question about subsets $S$ of the group $\mathbb Z_4^{2P}$: is $M_{P,Q}$ a degeneration of $\Theta_S$ for some $S$ with $32\log_2|S|\le32Q+37P$?
- The $A$-vectors form one orbit of the diagonal group $\langle\Delta\rangle^{\otimes b}\cong\mathbb Z_4^b$. They lie on the Segre variety, and each factor takes one of four harmonic points of $\mathbb P^1$.
- In the Fourier basis of $\mathbb C^{\mathbb Z_4^b}$ at $B$ and $C$, $\Theta_{\mathbb Z_4^b}$ is the structure tensor of the group algebra $\mathbb C[\mathbb Z_4^b]$, restricted to outputs in $\{0,1\}^b$.
- The T state enters only through the configuration of its four Pauli images. For a qubit $|0\rangle+z|1\rangle$, the Pauli images are the points $z,-z,1/z,-1/z$ of $\mathbb P^1$ in the affine coordinate. For $z=\omega$ they are the vertices of a square on the unit circle, a harmonic quadruple.

## Evidence

`attacks/auto-S43146-koszul-floor/README.md#01-floor`, Section 2.

## History

- 2026-12-03 proved by agent A (round `attacks/auto-S43146-koszul-floor`); awaiting a referee.
- 2026-12-03 fresh-context referee `03-referee-S44020.md`: Correct with minor fixes. The mathematics is confirmed, but the Statement must fix $V_B=V_C=\mathbb C^S$ for $\Theta_S$. Otherwise the "invertible" maps onto $\mathbb C^G$ need not exist. Two smaller points: the letters $X,Y,Z$ name both Paulis and maps, and the $A$-vectors form a subset of one orbit, not a whole orbit. Since the Statement is immutable, this card is deprecated and superseded by [[S44023]], which goes to a new referee.
