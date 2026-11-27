---
id: S36512
aliases: [S36512]
kind: theorem
title: twin padding - I = iP + (1-i) sqrt(P); doubling every term into random Z-twins gives a decomposition in which, under any distribution of computational restrictions, every restricted term of dimension at least D0 keeps an R5 partner on its own support with probability at least 1 - 4K^2 2^(-D0)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S34250, S36510]
assumes: []
concludes: []
related: [S35822, S36093, S36170, S36090, S35613, S36513, S36514]
proofs: [attacks/round55-beyond-linear/02-random-restrictions.md]
referees: [attacks/round55-beyond-linear/08-referee-02.md]
superseded_by:
tags: [restriction, padding, barrier, adversary, alignment, second-layer]
lean:
statement_sha: f7a26a6b761717a9
---

## Statement

(a) For every Hermitian Pauli $P$, $I=iP+(1-i)\sqrt P$ with $\sqrt P=\frac{1+i}2I+\frac{1-i}2P$ (a Clifford). For a stabilizer state $t$ and $a\in\mathbb F_2^n$: $Z^at=t\,(-1)^{a\cdot x}$ and $\sqrt{Z^a}\,t=t\,i^{a\cdot x}$ on $A_t$ (with $a\cdot x\in\{0,1\}$), so $t=i\,Z^at+(1-i)\sqrt{Z^a}\,t$, and the two twins have support $A_t$ and share every Hermitian stabilizer of $t$ whose $X$-part lies in $V_t\cap a^\perp$.
(b) Let $\phi$ be any vector, $T$ a decomposition of $\phi$ with $K$ terms, $\mathcal D$ any probability distribution on pairs $\rho=(R,\beta)$, $R\subseteq[n]$, $\beta\in\mathbb F_2^R$, and $D_0\ge4$. There is a decomposition $T^\sharp$ of $\phi$ with $|T^\sharp|\le2K$ such that with $\mathcal D$-probability at least $1-4K^22^{-D_0}$ every term $s$ of the merged restriction $T^{\sharp\rho}$ (proportional restricted terms combined, zero classes dropped) with $\dim A_s\ge D_0$ has a term $s'\ne s$ of $T^{\sharp\rho}$ with $A_{s'}=A_s$ such that the $X$-parts of the Hermitian Paulis fixing both $s,s'$ form a space of dimension $\ge\dim A_s-1$.

## Description

Value-level adversary against random-restriction loneliness: each term $t$ with $d_t\ge D_0$ is replaced by its two random $Z$-twins. Proof of (b): for fixed $\rho$ and a term with $d_{t^\rho}\ge D_0$, the twins become proportional only if $a_t$ vanishes on $V_t\cap\mathbb F_2^{\bar R}$ (probability $2^{-d_{t^\rho}}$), and a twin collides with a piece of another padded term only if $a_t$ restricted to that space takes one value determined by the other term (probability $\le2^{-d_{t^\rho}}$ each, four piece pairs per term); pieces of unpadded terms have dimension $<D_0$. Union bound, then fix a good choice of the $a_t$. On the good event no term of dimension $\ge D_0$ is lonely ([[S35822]]), the three-class lemma [[S36093]] is satisfied trivially, and the block-directed lemma [[S36170]] finds its Pauli. The twins cost only rate-1 moves (one R5 move kills both). Not the random-staircase cap S35613, which works at the level of flats; this one supplies genuine common Paulis. Limits: success probabilities below $4K^22^{-D_0}$ (e.g. local-lemma bounds) and restrictions to $|\pm\rangle$ are not covered; against a chosen restriction one twin functional can fail (even-weight codes on disjoint triples). The twins are hyperplane pairs and split reduction undoes them ([[S36514]]).

## Evidence

`attacks/round55-beyond-linear/02-random-restrictions.md`, Section 1.4 (Lemma C, Theorem D and remarks).

## History

- 2026-11-22 created in round 55 by line 02.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
