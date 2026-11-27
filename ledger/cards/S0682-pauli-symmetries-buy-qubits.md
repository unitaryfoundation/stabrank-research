---
id: S0682
aliases: [S0682]
kind: proposition
title: Pauli symmetries buy qubits: a_max(V) <= 2 r_X + a*(n - r) for an abelian Pauli stabilizer of rank r
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0563, S0680, S0373, S0100]
assumes: []
concludes: []
related: [S0689]
proofs: [attacks/round29-depth/04-depth-vs-qubits.md]
referees: [attacks/round29-depth/14-referee-04.md]
superseded_by:
tags: [exact, 2-adic, qubits, Pauli]
lean:
statement_sha: c9d91ddcab9f62f0
---

## Statement

Let $a^*(m)=\max\{a_{\max}(U):U\subseteq\mathbb Q(i)^{2^m}\text{ stabilizer-spanned}\}$. Let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned and $G$ an abelian group of Hermitian Pauli operators with $-I\notin G$ and $gV=V$ for all $g\in G$; let $r$ be the rank of $G$ and $r_X$ the $\mathbb F_2$-rank of the $X$-parts of its elements. Then
$$a_{\max}(V)\le2r_X+\max_\chi a_{\max}(V_\chi)\le2r_X+a^*(n-r),$$
where $V=\bigoplus_\chi V_\chi$ is the decomposition into joint eigenspaces of $G$ and each $V_\chi$ has the same $L_{V_\chi}/L_S(V_\chi)$ as a stabilizer-spanned span on $n-r$ qubits.

## Description

Induction on $r$. A $Z$-type generator splits $V$ over two complementary affine hyperplanes at cost $0$ (S0680 after an affine change of coordinates); a generator with an $X$-part costs $2$ (S0563), and its $\pm$ eigenspaces are lattice-isomorphic to their restrictions to $\{x_j=0\}$ (values on $\{x_j=1\}$ are unit multiples; rays correspond by S0373(3)). The remaining generators can be normalised to commute and to preserve the halves. Effective qubit count $n-r$; the corresponding enlargement statement (Pauli closure) is S0689.

Referee note (route 14): the normalisation of the remaining generators is: with $P$ having $\alpha_j=1$, pass to $G_0=\{g\in G:\alpha_j(g)=0\}$ (index $2$, $G=\langle P\rangle\times G_0$); $G_0$ acts on the $(n-1)$-qubit model injectively ($Z_j$ anticommutes with $P$, $-I\notin G$), with $X$-rank $r_X-1$. With $P=\pm Z_j$ (after a linear change of coordinates) nothing needs normalising, and the image of $G$ on a slice has rank $r-1$ and does not contain $-I$ (else $-P\in G$). The $X$-type case occurs exactly $r_X$ times.

## Evidence

`attacks/round29-depth/04-depth-vs-qubits.md` Corollary 1.3; re-derivation in `attacks/round29-depth/14-referee-04.md` (S0682).

## History

- 2026-10-10 created in round 29 by route 04.
- 2026-10-10 refereed Correct by round 29 route 14 (`attacks/round29-depth/14-referee-04.md` S0682: both cases of the induction, the lattice isomorphism $V_+\cong\pi_0V_+$, rank and $X$-rank bookkeeping of the residual group re-derived). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
