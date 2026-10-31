---
id: S2321
aliases: [S2321]
kind: lemma
title: Symmetric F2-matrix evaluation map B -> Ba is surjective for every nonzero vector a
status: refereed
priority: normal
date: 2026-10-22
round: attacks/round31-argon
uses: []
assumes: []
concludes: []
related: [S2320, S2322]
proofs: [attacks/round31-argon/02-diagonal-clifford-full-support.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N65.md]
superseded_by:
tags: [linear-algebra, F2, symmetric-matrices, diagonal-clifford, round31]
statement_sha: ada3a0a8532cb1c9
---

## Statement

For every integer $n \ge 1$ and every nonzero vector $a \in \mathbb{F}_2^n \setminus \{0\}$, the $\mathbb{F}_2$-linear evaluation map
$$E_a : \mathrm{Sym}_n(\mathbb{F}_2) \to \mathbb{F}_2^n, \qquad E_a(B) = B a,$$
from the space $\mathrm{Sym}_n(\mathbb{F}_2) = \{B \in \mathbb{F}_2^{n \times n} : B^T = B\}$ of symmetric $n \times n$ matrices over $\mathbb{F}_2$ to $\mathbb{F}_2^n$ is surjective, with $\dim_{\mathbb{F}_2} \ker E_a = \binom{n+1}{2} - n = \binom{n}{2}$. Consequently, for a uniformly random symmetric matrix $B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))$ and any $b \in \mathbb{F}_2^n$,
$$\Pr_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}[B a = b] = \begin{cases} 2^{-n} & \text{if } a \ne 0, \\ 1 & \text{if } a = 0 \text{ and } b = 0, \\ 0 & \text{if } a = 0 \text{ and } b \ne 0. \end{cases}$$

## Description

The linear-algebraic core of the diagonal-Clifford simultaneous full-support reduction [[S2322]]. Proof: fix $j \in \{1, \dots, n\}$ with $a_j = 1$. The diagonal elementary symmetric matrix $B^{(j,j)} = e_j e_j^T$ satisfies $B^{(j,j)} a = e_j$, and for $\ell \ne j$ the off-diagonal symmetric matrix $B^{(j,\ell)} = e_j e_\ell^T + e_\ell e_j^T$ satisfies $(B^{(j,\ell)} + a_\ell B^{(j,j)}) a = (a_\ell e_j + e_\ell) + a_\ell e_j = e_\ell$. Thus $\mathrm{im}(E_a)$ contains the standard basis $\{e_1, \dots, e_n\}$ of $\mathbb{F}_2^n$. Note that allowing arbitrary diagonal entries $B_{j,j} \in \mathbb{F}_2$ (corresponding to single-qubit $S_j$ gates) is essential: on alternating matrices $\mathrm{Alt}_n(\mathbb{F}_2)$ ($B_{j,j} = 0$, $CZ$ gates only), the image of $B \mapsto Ba$ is the hyperplane $a^\perp$ of dimension $n - 1$.

## Evidence

- Proved in `attacks/round31-argon/02-diagonal-clifford-full-support.md` Section 1.2 (Lemma 1.2) and Section 1.4.

## History

- 2026-10-22 created in round 31 by agent 02.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N65.md`): Correct. Explicit preimages of every $e_\ell$ check; rank-nullity gives $\binom n2$; equal fibres give the probabilities; the $a=0$ cases are trivial. |
