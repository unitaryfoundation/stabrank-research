---
id: S44023
aliases: [S44023]
kind: lemma
title: The Pauli configuration of T powers lies in one Z_4^b orbit - Lambda_G(T^b) equals (L_A x L_B x L_C) Theta_S with V_B = V_C = C^S, Theta_S = sum over k in S of (tensor_j (|0> + i^(k_j)|1>)) x |k> x |k>, S the letter image of G
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S43146-koszul-floor
uses: [S0001, S41561]
assumes: []
concludes: []
related: [S43146, S43147, S43102, S44020]
proofs: [attacks/auto-S43146-koszul-floor/README.md#01-floor]
referees: [attacks/auto-S43146-koszul-floor/referees.md#04-referee-s44023]
superseded_by:
tags: [T-state, tensor, asymptotic-spectrum, pauli-spectrum]
lean:
statement_sha: d963debd2cc7ec32
---

## Statement

Let $b\ge1$. For $k\in\mathbb Z_4^b$ let $v_k=\bigotimes_{j=1}^b(|0\rangle+i^{k_j}|1\rangle)\in(\mathbb C^2)^{\otimes b}$. For $S\subseteq\mathbb Z_4^b$ let $\Theta_S=\sum_{k\in S}(v_k)_A\otimes|k\rangle_B\otimes|k\rangle_C$, a tensor on $\{A,B,C\}$ with $V_A=(\mathbb C^2)^{\otimes b}$ and $V_B=V_C=\mathbb C^S$ (basis $|k\rangle$, $k\in S$).

Let $\kappa$ send a $b$-qubit Pauli operator $\lambda\,\sigma_1\otimes\dots\otimes\sigma_b$ ($\lambda$ a nonzero scalar, $\sigma_j\in\{I,X,Y,Z\}$) to the $k\in\mathbb Z_4^b$ with $k_j=0,1,2,3$ for $\sigma_j=I,Y,Z,X$.

Then, for every set $G$ of pairwise non-proportional $b$-qubit Pauli operators:
- $\kappa$ is injective on $G$;
- there are invertible linear maps $L_A$ on $V_A$ and $L_B,L_C:\mathbb C^{\kappa(G)}\to\mathbb C^G$ with $\Lambda_G(|T\rangle^{\otimes b})=(L_A\otimes L_B\otimes L_C)\,\Theta_{\kappa(G)}$, where $\Lambda_G$ is as in [[S43146]].

Moreover $v_k=(\Delta^{k_1}\otimes\dots\otimes\Delta^{k_b})\,v_0$ with $\Delta=\mathrm{diag}(1,i)$.

## Description

Supersedes [[S44021]], whose Statement left $V_B$ and $V_C$ unspecified.

**Proof** (`attacks/auto-S43146-koszul-floor/README.md#01-floor`, Section 2). With $\omega=e^{i\pi/4}$, each one-qubit Pauli sends $|T\rangle$ to a nonzero multiple of $|0\rangle+\omega i^{\kappa(\sigma)}|1\rangle$. Then:
- $L_A=\mathrm{diag}(1,\omega)^{\otimes b}$;
- $L_C$ is the relabelling $|\kappa(P_g)\rangle\mapsto|g\rangle$;
- $L_B$ is that relabelling followed by a diagonal rescaling.

All three maps are invertible because $\kappa$ is a bijection from $G$ onto $\kappa(G)$.

**Use.** CONF ([[S43146]]) asks about subsets $S$ of the group $\mathbb Z_4^{2P}$: is $M_{P,Q}$ a degeneration of $\Theta_S$ for some $S$ with $32\log_2|S|\le32Q+37P$?
- The $A$-vectors of $\Theta_S$ are a subset of one orbit of the diagonal group $\langle\Delta\rangle^{\otimes b}\cong\mathbb Z_4^b$. They lie on the Segre variety, and each factor is one of four harmonic points of $\mathbb P^1$. For a qubit $|0\rangle+z|1\rangle$ with $z\ne0$ the Pauli images are $z,-z,1/z,-1/z$ in the affine coordinate; for $z=\omega$ they are the vertices of a square on the unit circle.
- In the Fourier basis of $\mathbb C^{\mathbb Z_4^b}$ at $B$ and $C$, $\Theta_{\mathbb Z_4^b}$ is the structure tensor of the group algebra $\mathbb C[\mathbb Z_4^b]$ with its output restricted to $\{0,1\}^b$.
- If $S\subseteq S'$, then $\Theta_S$ is a restriction of $\Theta_{S'}$.

## Evidence

`attacks/auto-S43146-koszul-floor/README.md#01-floor`, Section 2.

## History

- 2026-12-03 proved by agent A (round `attacks/auto-S43146-koszul-floor`); supersedes S44021 after the referee of that card asked for $V_B=V_C=\mathbb C^S$ in the Statement; awaiting a new referee.
- 2026-12-03 fresh-context referee `04-referee-S44023.md`: Correct. The referee recomputed the letter map, the injectivity of $\kappa$, the three maps and their domains, the orbit identity, the harmonic square, and the group-algebra form in the unitary Fourier basis. One optional note was applied: $z\ne0$ in the Description. Status set to refereed.
